<script setup lang="ts">
interface TurnstileWidgetOptions {
  sitekey: string
  theme?: 'light' | 'dark' | 'auto'
  action?: string
  language?: string
  size?: 'normal' | 'flexible' | 'compact'
  callback: (token: string) => void
  'expired-callback'?: () => void
  'error-callback'?: () => void
}

interface TurnstileApi {
  render: (container: HTMLElement, options: TurnstileWidgetOptions) => string
  reset: (widgetId?: string) => void
  remove: (widgetId: string) => void
}

declare global {
  interface Window {
    turnstile?: TurnstileApi
  }
}

const props = defineProps<{ modelValue: string }>()
const emit = defineEmits<{
  'update:modelValue': [value: string]
  error: []
}>()

const runtimeConfig = useRuntimeConfig()
const { locale } = useI18n()
const siteKey = runtimeConfig.public.turnstileSiteKey as string
const container = ref<HTMLElement | null>(null)
const widgetId = ref<string | null>(null)
const unavailable = ref(false)

let scriptPromise: Promise<void> | null = null
let renderVersion = 0

function loadTurnstile() {
  if (window.turnstile) return Promise.resolve()
  if (scriptPromise) return scriptPromise

  scriptPromise = new Promise((resolve, reject) => {
    const existing = document.querySelector<HTMLScriptElement>('script[data-turnstile-api]')
    if (existing) {
      existing.addEventListener('load', () => resolve(), { once: true })
      existing.addEventListener('error', () => reject(new Error('Turnstile failed to load')), { once: true })
      return
    }

    const script = document.createElement('script')
    script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'
    script.async = true
    script.defer = true
    script.dataset.turnstileApi = 'true'
    script.onload = () => resolve()
    script.onerror = () => reject(new Error('Turnstile failed to load'))
    document.head.appendChild(script)
  })

  return scriptPromise
}

async function renderWidget() {
  const version = ++renderVersion
  if (!container.value || !siteKey) {
    unavailable.value = true
    return
  }

  try {
    await loadTurnstile()
    if (version !== renderVersion) return
    if (!container.value || !window.turnstile) throw new Error('Turnstile unavailable')
    widgetId.value = window.turnstile.render(container.value, {
      sitekey: siteKey,
      theme: 'dark',
      action: 'contact',
      language: locale.value === 'nl' ? 'nl' : 'en',
      size: 'normal',
      callback: token => emit('update:modelValue', token),
      'expired-callback': () => emit('update:modelValue', ''),
      'error-callback': () => {
        emit('update:modelValue', '')
        emit('error')
      },
    })
    unavailable.value = false
  } catch {
    if (version !== renderVersion) return
    unavailable.value = true
    emit('error')
  }
}

function reset() {
  emit('update:modelValue', '')
  if (widgetId.value) window.turnstile?.reset(widgetId.value)
}

defineExpose({ reset })

onMounted(() => void renderWidget())

watch(locale, () => {
  emit('update:modelValue', '')
  if (widgetId.value) window.turnstile?.remove(widgetId.value)
  widgetId.value = null
  void renderWidget()
})

onBeforeUnmount(() => {
  renderVersion++
  if (widgetId.value) window.turnstile?.remove(widgetId.value)
})
</script>

<template>
  <div class="contact-turnstile" aria-live="polite">
    <div class="contact-turnstile__frame">
      <div ref="container" class="contact-turnstile__widget" />
    </div>
    <p v-if="unavailable" class="contact-turnstile__error" role="status">
      {{ $t('contact.form.captchaUnavailable') }}
    </p>
  </div>
</template>

<style lang="scss" scoped>
.contact-turnstile {
  width: min(100%, 320px);
  margin-block: $space-2;

  &__frame {
    display: flex;
    align-items: center;
    min-height: 81px;
    padding: 7px 9px;
    border: 1px solid rgba($color-gold, 0.18);
    background: rgba($color-surface, 0.52);
    box-shadow: inset 2px 0 0 rgba($color-gold, 0.24);
  }

  &__widget {
    width: 100%;
    min-width: 0;
  }

  &__error {
    margin: $space-2 0 0;
    color: $color-text-muted;
    font-size: $text-sm;
  }
}
</style>
