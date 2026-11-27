<script setup lang="ts">
import { localeList, resolveLocaleMessage } from '~/utils/i18n'
import ContactTurnstile from '~/components/contact/ContactTurnstile.vue'
import { PROJECT_PRICING } from '~/data/projectPricing'

const contact = useSectionTranslations('contact')
const estimator = useSectionTranslations('projectEstimator')
const route = useRoute()
const localePath = useLocalePath()
const { attribution } = useSiteAttribution()
const formRef = ref<HTMLFormElement | null>(null)
const form = reactive({ name: '', email: '', message: '' })
const honeypot = ref('')
const token = ref('')
const turnstile = ref<{ reset: () => void } | null>(null)
const captchaOpen = ref(false)
const pendingSubmit = ref(false)
const started = ref(false)
const status = ref<'idle' | 'loading' | 'success' | 'error'>('idle')
const errorKey = ref('error')
const feedback = ref<'success' | 'error' | null>(null)
const rootRef = ref<HTMLElement | null>(null)
const finaleRef = ref<HTMLElement | null>(null)
const journeyReady = ref(false)
const isSubmitting = computed(() => status.value === 'loading')
const packageKeys = { 'one-page': 'onePage', business: 'business', portfolio: 'portfolio', webshop: 'webshop', webapp: 'webapp' } as const
const selectedPackage = computed(() => {
  const value = route.query.package
  return typeof value === 'string' && Object.hasOwn(PROJECT_PRICING.types, value)
    ? value as keyof typeof packageKeys
    : null
})
const packageLabel = computed(() => selectedPackage.value ? estimator.t(`pricing.options.${packageKeys[selectedPackage.value]}.title`) : '')

const {
  phase: txPhase,
  encryptSubStep,
  sessionId,
  operatorCipher,
  addressCipher,
  cipherLines,
  aesBlocks,
  keyIv,
  keySession,
  keyProgress,
  payloadHash,
  hashProgress,
  transmitProgress,
  transmitHop,
  encryptProgress,
  telemetry,
  runPreparePhase,
  runEncryptPhase,
  runHashPhase,
  runTransmitPhase,
  reset: resetTransmit,
} = useContactTransmitAnimation()

const transmitHops = computed(() => {
  const raw = contact.tm('page.transmit.hops')
  return localeList<string>(raw).map(h => resolveLocaleMessage(h, contact.rt))
})

const encryptStepLabel = computed(() => {
  if (txPhase.value === 'prepare') return contact.t('page.transmit.prepareLabel')
  if (txPhase.value === 'hash') return contact.t('page.transmit.hashVerifyLabel')
  if (txPhase.value !== 'encrypt') return ''
  if (encryptSubStep.value === 'metadata') return contact.t('page.transmit.metadataLabel')
  if (encryptSubStep.value === 'keygen') return contact.t('page.transmit.keygenLabel')
  return contact.t('page.transmit.encryptLabel')
})

const isTransmitting = computed(() => txPhase.value !== 'idle')

const txStatus = computed(() => {
  if (txPhase.value === 'prepare') return contact.t('page.transmit.prepareLabel')
  if (txPhase.value === 'encrypt') return encryptStepLabel.value
  if (txPhase.value === 'hash') return contact.t('page.transmit.hashVerifyLabel')
  if (txPhase.value === 'transmit') return contact.t('page.transmit.transmitLabel')
  if (txPhase.value === 'complete' && status.value === 'success') return contact.t('page.transmit.statusSuccess')
  if (txPhase.value === 'complete' && status.value === 'error') return contact.t('page.transmit.statusError')
  if (status.value === 'loading') return contact.t('page.transmit.statusLoading')
  if (status.value === 'success') return contact.t('page.transmit.statusSuccess')
  if (status.value === 'error') return contact.t('page.transmit.statusError')
  return contact.t('page.transmit.statusIdle')
})

function startForm() {
  if (started.value) return
  started.value = true
  trackSiteAction('contact_start')
}

function captchaFailed() {
  pendingSubmit.value = false
  errorKey.value = 'captchaUnavailable'
  status.value = 'error'
  trackSiteAction('contact_captcha_error')
}

watch(token, value => {
  if (value && pendingSubmit.value) {
    pendingSubmit.value = false
    void submitForm()
  }
})

async function submitForm() {
  if (isSubmitting.value || isTransmitting.value || status.value === 'success' || honeypot.value) return
  if (!formRef.value?.reportValidity()) return
  startForm()
  if (!token.value) {
    pendingSubmit.value = true
    captchaOpen.value = true
    return
  }
  feedback.value = null
  status.value = 'loading'
  trackSiteAction('contact_submit')
  try {
    const payload = {
      ...form,
      website: honeypot.value,
      turnstileToken: token.value,
      package: selectedPackage.value || undefined,
      source: attribution.value.source,
      campaign: attribution.value.campaign,
    }
    await runPreparePhase()
    await runEncryptPhase(payload.name, payload.email, payload.message)
    await runHashPhase(payload.name, payload.email, payload.message)
    await Promise.all([
      runTransmitPhase(transmitHops.value.length),
      $fetch('/api/contact', { method: 'POST', body: payload }),
    ])
    status.value = 'success'
    txPhase.value = 'complete'
    feedback.value = 'success'
    form.name = ''
    form.email = ''
    form.message = ''
    captchaOpen.value = false
    token.value = ''
  } catch (error: unknown) {
    const code = (error as { data?: { data?: { code?: string } } })?.data?.data?.code
    errorKey.value = code === 'captcha' ? 'captchaUnavailable' : 'error'
    status.value = 'error'
    txPhase.value = 'complete'
    feedback.value = 'error'
    trackSiteAction(code === 'captcha' ? 'contact_captcha_error' : 'contact_send_error')
    turnstile.value?.reset()
  } finally {
    resetTimer = setTimeout(() => resetTransmit(), 3200)
  }
}

let resetTimer: ReturnType<typeof setTimeout> | undefined
onMounted(() => { journeyReady.value = true })
onBeforeUnmount(() => clearTimeout(resetTimer))
watch(() => form.message, (message) => {
  if (message && status.value === 'success' && !isTransmitting.value) {
    status.value = 'idle'
    feedback.value = null
  }
})

</script>

<template>
  <div ref="rootRef" class="contact-journey contact-page">
    <ClientOnly><ContactCommBackdrop :root="rootRef" :finale="finaleRef" :ready="journeyReady" :active-chapter="0" :transmit-active="isTransmitting" /></ClientOnly>
    <header class="contact-journey__hero" data-page-hero>
      <div class="contact-journey__hero-inner container">
        <span class="section-label" data-hero-fade>{{ contact.t('page.hero.label') }}</span>
        <UiStaggeredHeroTitle :text="contact.t('page.hero.heading')" class="contact-journey__heading" :delay="0.12" :supporting-at="0.2" />
        <p class="contact-journey__intro" data-hero-fade>{{ contact.t('page.hero.intro') }}</p>
        <div class="contact-page__hero-contact" data-hero-fade>
          <a :href="`mailto:${contact.t('email')}`" class="contact-page__email link-slide" @click="trackSiteAction('email_click')">{{ contact.t('email') }}</a>
          <span class="contact-page__response label">{{ contact.t('page.direct.responseTime') }}</span>
        </div>
      </div>
    </header>
    <section ref="finaleRef" class="contact-page__form-section section"><div class="container">
<div class="contact-terminal">
              <div class="contact-terminal__header font-mono">
                <span class="contact-terminal__prompt">{{ contact.t('page.transmit.terminalPrompt') }}</span>
                <span
                  class="contact-terminal__status"
                  :class="{
                    'contact-terminal__status--ok': status === 'success',
                    'contact-terminal__status--err': status === 'error',
                    'contact-terminal__status--busy': isTransmitting || status === 'loading',
                  }"
                >
                  {{ txStatus }}
                </span>
              </div>

              <div class="contact-terminal__body" :class="{ 'contact-terminal__body--locked': isTransmitting }">
                <div class="contact-terminal__intro">
                  <span class="section-label">{{ contact.t('page.transmit.label') }}</span>
                  <h2 class="contact-terminal__heading font-display">{{ contact.t('page.transmit.heading') }}</h2>
                  <p class="contact-terminal__subtext">{{ contact.t('page.transmit.subtext') }}</p>
                  <p v-if="packageLabel" class="contact-terminal__subtext">{{ contact.t('form.selectedPackage', { name: packageLabel }) }}</p>
                  <p class="contact-terminal__privacy">{{ contact.t('page.form.privacy') }}</p>
                </div>

                <form
                  ref="formRef" class="contact-terminal__form"
                  :class="{ 'contact-terminal__form--hidden': isTransmitting }"
                  @submit.prevent="submitForm" @focusin="startForm"
                >
                  <div class="contact-terminal__field">
                    <label for="contact-name" class="font-mono">{{ contact.t('form.name') }}</label>
                    <input
                      id="contact-name" maxlength="120"
                      v-model="form.name"
                      type="text"
                      required
                      autocomplete="name"
                      :disabled="isTransmitting || isSubmitting"
                    >
                  </div>
                  <div class="contact-terminal__field">
                    <label for="contact-email" class="font-mono">{{ contact.t('form.email') }}</label>
                    <input
                      id="contact-email" maxlength="254"
                      v-model="form.email"
                      type="email"
                      required
                      autocomplete="email"
                      :disabled="isTransmitting || isSubmitting"
                    >
                  </div>
                  <div class="contact-terminal__field">
                    <label for="contact-message" class="font-mono">{{ contact.t('form.message') }}</label>
                    <textarea
                      id="contact-message" maxlength="5000"
                      v-model="form.message"
                      rows="5"
                      required
                      :disabled="isTransmitting || isSubmitting"
                    />
                  </div>
                  <input
                    v-model="honeypot"
                    type="text"
                    name="website"
                    tabindex="-1"
                    autocomplete="off"
                    class="contact-terminal__honeypot"
                    aria-hidden="true"
                  >
                  <div class="contact-terminal__captcha">
                    <ContactTurnstile v-if="captchaOpen" ref="turnstile" v-model="token" @error="captchaFailed" />
                  </div>
                  <GsapMagneticButton type="submit" class="contact-terminal__submit" :disabled="isTransmitting || isSubmitting">
                    {{ isTransmitting || isSubmitting ? contact.t('form.loading') : contact.t('form.submit') }}
                    <span aria-hidden="true">→</span>
                  </GsapMagneticButton>
                </form>

                <Transition name="contact-tx">
                  <div
                    v-if="isTransmitting"
                    class="contact-transmit font-mono"
                    aria-live="polite"
                  >
                    <div v-if="txPhase === 'prepare'" class="contact-transmit__block">
                      <div class="contact-transmit__label">
                        {{ contact.t('page.transmit.prepareLabel') }}
                      </div>
                      <div class="contact-transmit__session">
                        <span class="contact-transmit__session-key">{{ contact.t('page.transmit.sessionLabel') }}</span>
                        <code>{{ sessionId || '…' }}</code>
                      </div>
                      <div class="contact-transmit__scanline" aria-hidden="true" />
                    </div>

                    <div v-if="txPhase === 'encrypt'" class="contact-transmit__block">
                      <div class="contact-transmit__label">
                        {{ encryptStepLabel }}
                        <span class="contact-transmit__pct">{{ encryptProgress }}%</span>
                      </div>

                      <div v-if="encryptSubStep === 'metadata'" class="contact-transmit__meta">
                        <div class="contact-transmit__meta-row">
                          <span>{{ contact.t('page.transmit.operatorField') }}</span>
                          <code>{{ operatorCipher || '…' }}</code>
                        </div>
                        <div class="contact-transmit__meta-row">
                          <span>{{ contact.t('page.transmit.addressField') }}</span>
                          <code>{{ addressCipher || '…' }}</code>
                        </div>
                      </div>

                      <template v-if="encryptSubStep === 'payload'">
                        <div class="contact-transmit__blocks-label">{{ contact.t('page.transmit.blocksLabel') }}</div>
                        <div class="contact-transmit__blocks" aria-hidden="true">
                          <span
                            v-for="(block, i) in aesBlocks"
                            :key="`blk-${i}`"
                            class="contact-transmit__block-cell"
                            :class="`contact-transmit__block-cell--${block}`"
                          />
                        </div>
                        <div class="contact-transmit__cipher-wrap">
                          <pre class="contact-transmit__cipher">{{ cipherLines.join('\n') || '…' }}</pre>
                          <div class="contact-transmit__scanline" aria-hidden="true" />
                        </div>
                      </template>

                      <div v-if="encryptSubStep === 'keygen'" class="contact-transmit__keys">
                        <div class="contact-transmit__key-row">
                          <span>{{ contact.t('page.transmit.keyIvLabel') }}</span>
                          <code>{{ keyIv || '…' }}</code>
                        </div>
                        <div class="contact-transmit__key-row">
                          <span>{{ contact.t('page.transmit.keySessionLabel') }}</span>
                          <code>{{ keySession || '…' }}</code>
                        </div>
                        <div class="contact-transmit__key-bar">
                          <div class="contact-transmit__key-bar-fill" :style="{ width: `${keyProgress}%` }" />
                        </div>
                      </div>
                    </div>

                    <div v-if="txPhase === 'hash'" class="contact-transmit__block">
                      <div class="contact-transmit__label">
                        {{ contact.t('page.transmit.hashVerifyLabel') }}
                        <span class="contact-transmit__pct">{{ hashProgress }}%</span>
                      </div>
                      <div class="contact-transmit__hash">
                        <span class="contact-transmit__hash-key">{{ contact.t('page.transmit.hashLabel') }}</span>
                        <code>{{ payloadHash || '…' }}</code>
                      </div>
                    </div>

                    <div v-if="txPhase === 'transmit'" class="contact-transmit__block">
                      <div class="contact-transmit__label">
                        {{ contact.t('page.transmit.transmitLabel') }}
                        <span class="contact-transmit__pct">{{ transmitProgress }}%</span>
                      </div>

                      <div class="contact-transmit__hops">
                        <span
                          v-for="(hop, i) in transmitHops"
                          :key="`hop-${i}`"
                          class="contact-transmit__hop"
                          :class="{
                            'contact-transmit__hop--done': i < transmitHop,
                            'contact-transmit__hop--active': i === transmitHop,
                          }"
                        >
                          {{ hop }}
                        </span>
                      </div>

                      <div class="contact-transmit__bar">
                        <div class="contact-transmit__bar-fill" :style="{ width: `${transmitProgress}%` }">
                          <span class="contact-transmit__bar-glow" aria-hidden="true" />
                        </div>
                      </div>

                      <div class="contact-transmit__telemetry">
                        <span>{{ contact.t('page.transmit.telemetry.snr') }} {{ telemetry.snr.toFixed(1) }} dB</span>
                        <span>{{ contact.t('page.transmit.telemetry.latency') }} {{ Math.round(telemetry.latency) }} ms</span>
                        <span>{{ contact.t('page.transmit.telemetry.bitrate') }} {{ telemetry.bitrate }} kbps</span>
                      </div>

                      <p class="contact-transmit__route">{{ contact.t('page.transmit.route') }}</p>

                      <div class="contact-transmit__packets" aria-hidden="true">
                        <span
                          v-for="i in 6"
                          :key="`pkt-${i}`"
                          class="contact-transmit__packet"
                          :style="{ animationDelay: `${i * 0.28}s`, animationDuration: `${1.1 + (i % 3) * 0.25}s` }"
                        >
                          {{ contact.t('page.transmit.packet') }}-{{ String(i).padStart(2, '0') }}
                        </span>
                      </div>
                    </div>

                    <div
                      v-if="txPhase === 'complete'"
                      class="contact-transmit__result"
                      :class="status === 'success'
                        ? 'contact-transmit__result--ok'
                        : 'contact-transmit__result--err'"
                      role="status"
                    >
                      <span class="contact-transmit__result-code font-mono">
                        {{ status === 'success' ? 'ACK // 200' : 'NACK // 500' }}
                      </span>
                      <p class="contact-transmit__result-text">
                        {{ status === 'success' ? contact.t('form.success') : contact.t('form.error') }}
                      </p>
                    </div>
                  </div>
                </Transition>

                <Transition name="contact-tx">
                  <p
                    v-if="feedback"
                    class="contact-terminal__feedback font-mono"
                    :class="feedback === 'success'
                      ? 'contact-terminal__feedback--ok'
                      : 'contact-terminal__feedback--err'"
                    role="status"
                  >
                    {{ feedback === 'success' ? contact.t('form.success') : contact.t('form.error') }}
                  </p>
                </Transition>
              </div>

              <span class="contact-terminal__corner contact-terminal__corner--tl" aria-hidden="true" />
              <span class="contact-terminal__corner contact-terminal__corner--tr" aria-hidden="true" />
              <span class="contact-terminal__corner contact-terminal__corner--bl" aria-hidden="true" />
              <span class="contact-terminal__corner contact-terminal__corner--br" aria-hidden="true" />
            </div>
</div></section></div>
</template>
<style lang="scss" scoped>
.contact-journey {
  position: relative;
  z-index: 2;
  background: transparent;
  overflow: visible;

  --contact-hud-top: calc(88px + 10px);
  --contact-hud-bottom: clamp(14px, 2vh, 24px);
  --contact-hud-height: calc(100dvh - var(--contact-hud-top) - var(--contact-hud-bottom));

  &__hero {
    position: relative;
    min-height: 100vh;
    min-height: 100dvh;
    display: flex;
    align-items: center;
    padding: clamp(120px, 18vh, 180px) 0 clamp(64px, 10vh, 96px);
    z-index: 2;

    @media (min-width: 1100px) {
      padding-top: clamp(108px, 14vh, 148px);
    }
  }

  &__hero-inner {
    position: relative;
    z-index: 2;
    max-width: min(920px, 90vw);

    @media (min-width: 1100px) {
      padding-left: clamp(108px, 11vw, 148px);
    }
  }

  &__stamp {
    display: block;
    width: fit-content;
    font-size: 9px;
    letter-spacing: $tracking-wider;
    color: rgba($color-gold, 0.55);
    border: 1px solid rgba($color-gold, 0.25);
    padding: 4px 10px;
    margin-bottom: $space-5;
  }

  &__hero-inner > .section-label {
    display: flex;
    width: fit-content;
  }

  &__file-id {
    font-size: 10px;
    letter-spacing: $tracking-wider;
    color: $color-text-faint;
    margin-bottom: $space-4;
  }

  &__heading {
    margin-block: $space-6;
  }

  &__intro {
    font-size: clamp($text-lg, 1vw + 1rem, $text-xl);
    line-height: $leading-relaxed;
    color: $color-text-muted;
    max-width: 52ch;
    margin-bottom: $space-5;
  }

  &__hero-meta {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: $space-4;
    margin-bottom: $space-8;
  }

  &__hero-available {
    color: #4caf50;
  }

  &__hint {
    font-size: $text-xs;
    letter-spacing: $tracking-wider;
    text-transform: uppercase;
    color: $color-text-faint;
  }

  &__hud {
    position: fixed;
    inset: var(--contact-hud-top) clamp(14px, 2.2vw, 32px) var(--contact-hud-bottom) clamp(14px, 2.2vw, 32px);
    z-index: 3;
    pointer-events: none;

    @media (max-width: 1099px) {
      display: none;
    }
  }

  &__hud-frame {
    position: relative;
    width: 100%;
    height: 100%;
    border: 1px solid rgba($color-gold, 0.09);
  }

  &__hud-corner {
    position: absolute;
    width: 18px;
    height: 18px;
    border-color: rgba($color-gold, 0.28);
    border-style: solid;

    &--tl { top: -1px; left: -1px; border-width: 1px 0 0 1px; }
    &--tr { top: -1px; right: -1px; border-width: 1px 1px 0 0; }
    &--bl { bottom: -1px; left: -1px; border-width: 0 0 1px 1px; }
    &--br { bottom: -1px; right: -1px; border-width: 0 1px 1px 0; }
  }

  &__spine {
    position: absolute;
    left: clamp(14px, 1.6vw, 22px);
    top: clamp(20px, 4vh, 36px);
    bottom: clamp(20px, 4vh, 36px);
    display: flex;
    align-items: stretch;
    gap: 10px;
    max-width: 96px;
  }

  &__spine-track {
    position: relative;
    width: 1px;
    flex-shrink: 0;
    align-self: stretch;
    background: rgba($color-gold, 0.12);
    overflow: hidden;
  }

  &__spine-fill {
    position: absolute;
    inset: 0;
    background: linear-gradient(to bottom, $color-gold-dark, $color-gold-light);
    transform-origin: top center;
    transform: scaleY(0);
  }

  &__spine-points {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex: 1;
    min-height: 0;
    list-style: none;
    padding: 2px 0;
    margin: 0;
  }

  &__spine-point {
    display: flex;
    align-items: center;
    gap: 7px;
    opacity: 0.35;
    transition: opacity $dur-med $ease-gold;

    &--active { opacity: 1; }
  }

  &__spine-dot {
    width: 6px;
    height: 6px;
    flex-shrink: 0;
    border-radius: 50%;
    border: 1px solid rgba($color-gold, 0.45);
    background: $color-bg;

    .contact-journey__spine-point--active & {
      background: $color-gold;
      border-color: $color-gold-light;
      box-shadow: 0 0 10px rgba($color-gold, 0.45);
    }
  }

  &__spine-label {
    font-size: 7px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: $color-text-faint;
    white-space: nowrap;
    line-height: 1.2;

    .contact-journey__spine-point--active & {
      color: $color-gold;
    }
  }

  &__route {
    position: relative;
    z-index: 2;

    @media (min-width: 1100px) {
      padding-left: clamp(108px, 11vw, 148px);
    }
  }
}

.contact-chapter {
  position: relative;
  min-height: 125vh;
  background: transparent;

  &--mobile {
    min-height: auto;
    padding-block: clamp(56px, 12vh, 88px);
  }

  &--finale {
    min-height: 100vh;
    min-height: 100dvh;
    display: flex;
    overflow: hidden;

    @media (min-width: 1100px) {
      align-items: stretch;
      justify-content: center;
    }
  }

  &__sticky {
    position: sticky;
    top: 0;
    min-height: 100vh;
    min-height: 100dvh;
    display: flex;
    align-items: center;
    z-index: 2;

    .contact-chapter--finale & {
      @media (min-width: 1100px) {
        position: relative;
        top: auto;
        width: 100%;
        min-height: var(--contact-hud-height);
        height: var(--contact-hud-height);
        margin-top: var(--contact-hud-top);
        margin-bottom: var(--contact-hud-bottom);
        align-items: center;
        justify-content: center;
      }
    }

    .contact-chapter--mobile & {
      position: relative;
      top: auto;
      min-height: auto;
    }
  }

  &__code {
    position: absolute;
    top: clamp(80px, 12vh, 120px);
    right: clamp(16px, 4vw, 48px);
    font-size: clamp(4rem, 10vw, 9rem);
    font-weight: 300;
    line-height: 1;
    color: $color-gold;
    opacity: 0.06;
    pointer-events: none;
    user-select: none;
    letter-spacing: -0.04em;

    .contact-chapter--finale & {
      @media (min-width: 1100px) {
        top: 50%;
        right: clamp(12px, 4vw, 48px);
        transform: translateY(-50%);
      }
    }
  }

  &__inner {
    width: 100%;
    padding-block: clamp(48px, 8vh, 80px);

    .contact-chapter--finale & {
      @media (min-width: 1100px) {
        padding-block: 0;
      }
    }
  }

  &__content {
    max-width: min(520px, 92vw);
    margin-left: auto;
    margin-right: clamp(16px, 4vw, 48px);

    &--wide {
      max-width: min(680px, 94vw);
      margin-left: clamp(16px, 4vw, 48px);
      margin-right: auto;
    }

    @media (max-width: 1099px) {
      margin-left: auto;
      margin-right: auto;
    }
  }

  &__title {
    @include type-section-title;

    margin-block: $space-5;
  }

  &__title-word {
    display: inline-block;
    overflow: hidden;
    margin-right: 0.18em;
  }

  &__title-inner {
    display: inline-block;
  }

  &__desc {
    font-size: $text-lg;
    line-height: $leading-relaxed;
    color: $color-text-muted;
    margin-bottom: $space-6;
    max-width: 48ch;
  }
}

.contact-telemetry {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: $space-2;

  &__line {
    font-size: 10px;
    letter-spacing: 0.06em;
    color: rgba($color-gold, 0.65);
    padding: 6px 10px;
    border-left: 2px solid rgba($color-gold, 0.35);
    background: rgba($color-surface, 0.45);
  }
}

.contact-node-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: $space-3;

  @media (min-width: 640px) {
    grid-template-columns: repeat(3, 1fr);
  }

  &__item {
    padding: $space-4;
    border: 1px solid rgba($color-gold, 0.15);
    background: rgba($color-surface, 0.55);
    transition: border-color $duration-fast $ease-out-expo;

    &:hover {
      border-color: rgba($color-gold, 0.35);
    }
  }

  &__code {
    display: block;
    font-size: 9px;
    letter-spacing: 0.14em;
    color: rgba($color-gold, 0.55);
    margin-bottom: $space-2;
  }

  &__name {
    font-size: $text-sm;
    color: $color-text;
    margin-bottom: $space-2;
  }

  &__status {
    font-size: 9px;
    letter-spacing: 0.08em;
    color: $color-text-faint;
  }
}

.contact-directives {
  list-style: none;
  padding: 0;
  margin: 0 0 $space-6;
  display: flex;
  flex-direction: column;
  gap: $space-3;

  &__item {
    display: flex;
    align-items: baseline;
    gap: $space-3;
    font-size: $text-sm;
    color: $color-text-muted;
    padding: $space-3 $space-4;
    border: 1px solid rgba($color-gold, 0.1);
    background: rgba($color-surface, 0.35);
  }

  &__index {
    font-size: 10px;
    color: rgba($color-gold, 0.6);
    flex-shrink: 0;
  }
}

.contact-email-link {
  display: inline-block;
  font-size: $text-sm;
  letter-spacing: 0.06em;
  color: $color-gold;
  transition: color $duration-fast $ease-out-expo;

  &:hover {
    color: $color-gold-light;
  }
}

.contact-terminal {
  position: relative;
  width: 100%;
  max-width: min(920px, 94vw);
  margin-inline: auto;
  border: 1px solid rgba($color-gold, 0.22);
  background: rgba(8, 8, 10, 0.82);
  backdrop-filter: blur(12px);

  &__header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: $space-3;
    padding: $space-3 $space-5;
    border-bottom: 1px solid rgba($color-gold, 0.12);
    font-size: 9px;
    letter-spacing: 0.08em;
  }

  &__prompt {
    color: rgba($color-gold, 0.55);
  }

  &__status {
    color: $color-text-faint;

    &--ok { color: rgba($color-gold, 0.9); }
    &--err { color: $color-accent-alt; }
    &--busy { color: rgba($color-gold-light, 0.75); }
  }

  &__body {
    display: grid;
    gap: $space-6;
    padding: clamp($space-6, 4vw, $space-8);
    position: relative;

    @media (min-width: 768px) {
      grid-template-columns: 1fr 1.1fr;
      align-items: start;
    }

    &--locked {
      min-height: clamp(280px, 36vh, 420px);
    }
  }

  &__heading {
    @include type-section-title;

    margin-block: $space-4;
  }

  &__subtext {
    font-size: $text-base;
    color: $color-text-muted;
    line-height: $leading-relaxed;
    max-width: 36ch;
    margin-bottom: $space-5;
  }

  &__direct {
    display: flex;
    flex-direction: column;
    gap: $space-2;
    margin-bottom: $space-5;

    .label {
      color: $color-text-faint;
    }
  }

  &__email {
    font-family: $font-display;
    font-size: $text-xl;
    font-weight: 300;
    color: $color-text;
  }

  &__response {
    color: $color-text-faint;
  }

  &__availability {
    display: flex;
    align-items: center;
    gap: $space-4;
    padding: $space-4 $space-5;
    margin-bottom: $space-5;
    border: 1px solid rgba(76, 175, 80, 0.28);
    border-radius: $radius-lg;
    background: rgba(76, 175, 80, 0.05);
  }

  &__availability-dot {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: #4caf50;
    flex-shrink: 0;
    box-shadow: 0 0 0 0 rgba(76, 175, 80, 0.4);
    animation: availability-ping 2s ease-out infinite;
  }

  &__availability-status {
    color: #4caf50;
    margin-bottom: 2px;
  }

  &__availability-detail {
    color: $color-text-faint;
  }

  &__honeypot {
    position: absolute;
    left: -9999px;
    width: 1px;
    height: 1px;
    opacity: 0;
    pointer-events: none;
  }

  &__form {
    display: flex;
    flex-direction: column;
    gap: $space-4;
    transition: opacity 0.35s $ease-out-expo;

    &--hidden {
      opacity: 0;
      pointer-events: none;
      position: absolute;
      inset: 0;
      visibility: hidden;
    }
  }

  &__field {
    display: flex;
    flex-direction: column;
    gap: $space-2;

    label {
      font-size: 9px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: $color-text-faint;
    }

    input,
    textarea {
      background: rgba($color-surface, 0.8);
      border: 1px solid rgba($color-gold, 0.18);
      border-radius: $border-radius-sm;
      padding: $space-3 $space-4;
      color: $color-text;
      font-family: $font-body;
      font-size: $text-base;
      transition: border-color $duration-fast $ease-out-expo;

      &:focus {
        outline: none;
        border-color: rgba($color-gold, 0.55);
      }
    }

    textarea {
      resize: vertical;
      min-height: 120px;
    }
  }

  &__submit {
    align-self: flex-start;
    margin-top: $space-2;
  }

  &__social {
    margin-top: $space-5;
  }

  &__social-label {
    display: block;
    font-size: 9px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: $color-text-faint;
    margin-bottom: $space-2;
  }

  &__social-links {
    display: flex;
    flex-wrap: wrap;
    gap: $space-2;
  }

  &__social-link {
    display: inline-flex;
    align-items: center;
    gap: $space-2;
    padding: $space-2 $space-3;
    font-size: 9px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: rgba($color-gold, 0.72);
    border: 1px solid rgba($color-gold, 0.15);
    background: rgba($color-surface, 0.45);
    transition: color $duration-fast $ease-out-expo, border-color $duration-fast $ease-out-expo;

    &:hover {
      color: $color-gold-light;
      border-color: rgba($color-gold, 0.35);
    }
  }

  &__social-icon {
    width: 14px;
    height: 14px;
    flex-shrink: 0;
  }

  &__corner {
    position: absolute;
    width: 14px;
    height: 14px;
    border-color: rgba($color-gold, 0.45);
    border-style: solid;

    &--tl { top: -1px; left: -1px; border-width: 1px 0 0 1px; }
    &--tr { top: -1px; right: -1px; border-width: 1px 1px 0 0; }
    &--bl { bottom: -1px; left: -1px; border-width: 0 0 1px 1px; }
    &--br { bottom: -1px; right: -1px; border-width: 0 1px 1px 0; }
  }
}

.contact-transmit {
  grid-column: 1 / -1;
  display: flex;
  flex-direction: column;
  gap: $space-5;
  padding: $space-4;
  border: 1px solid rgba($color-gold, 0.18);
  background: rgba(8, 8, 12, 0.92);

  &__block {
    display: flex;
    flex-direction: column;
    gap: $space-3;
  }

  &__label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 9px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: rgba($color-gold, 0.75);
  }

  &__pct {
    color: rgba($color-gold-light, 0.9);
  }

  &__session {
    display: flex;
    flex-direction: column;
    gap: 4px;
    font-size: 9px;

    code {
      font-family: $font-mono;
      font-size: 10px;
      letter-spacing: 0.1em;
      color: rgba($color-gold-light, 0.88);
    }
  }

  &__session-key {
    color: $color-text-faint;
    letter-spacing: 0.12em;
  }

  &__meta,
  &__keys {
    display: flex;
    flex-direction: column;
    gap: $space-2;
  }

  &__meta-row,
  &__key-row {
    display: grid;
    grid-template-columns: 72px 1fr;
    gap: $space-2;
    align-items: start;
    font-size: 9px;

    span {
      color: $color-text-faint;
      letter-spacing: 0.1em;
      padding-top: 2px;
    }

    code {
      font-family: $font-mono;
      font-size: 9px;
      letter-spacing: 0.06em;
      color: rgba($color-gold-light, 0.82);
      word-break: break-all;
    }
  }

  &__blocks-label {
    font-size: 8px;
    letter-spacing: 0.14em;
    color: rgba($color-gold, 0.45);
  }

  &__blocks {
    display: inline-grid;
    grid-template-columns: repeat(4, 11px);
    gap: 3px;
    width: fit-content;
    max-width: 100%;
  }

  &__block-cell {
    width: 11px;
    height: 11px;
    border: 1px solid rgba($color-gold, 0.12);
    background: rgba($color-bg, 0.6);
    transition: background 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;

    &--scrambling {
      border-color: rgba($color-gold, 0.35);
      background: rgba($color-gold, 0.08);
      animation: contact-blk-pulse 0.45s ease-in-out infinite alternate;
    }

    &--sealed {
      border-color: rgba($color-gold, 0.5);
      background: rgba($color-gold, 0.14);
      box-shadow: inset 0 0 8px rgba($color-gold, 0.12);
    }
  }

  &__key-bar {
    height: 2px;
    background: rgba($color-gold, 0.1);
    overflow: hidden;
  }

  &__key-bar-fill {
    height: 100%;
    background: linear-gradient(90deg, $color-gold-dark, $color-gold-light);
    box-shadow: 0 0 8px rgba($color-gold, 0.35);
    transition: width 0.06s linear;
  }

  &__cipher-wrap {
    position: relative;
    max-height: 120px;
    overflow: hidden;
    border: 1px solid rgba($color-gold, 0.12);
    background: rgba($color-bg, 0.85);
    padding: $space-3;
  }

  &__scanline {
    position: absolute;
    inset: 0;
    pointer-events: none;
    background: linear-gradient(
      180deg,
      transparent 0%,
      rgba($color-gold, 0.06) 48%,
      rgba($color-gold, 0.14) 50%,
      rgba($color-gold, 0.06) 52%,
      transparent 100%
    );
    background-size: 100% 200%;
    animation: contact-tx-scan 2.4s linear infinite;
  }

  &__cipher {
    margin: 0;
    font-size: 10px;
    line-height: 1.55;
    letter-spacing: 0.06em;
    color: rgba($color-gold-light, 0.82);
    word-break: break-all;
    white-space: pre-wrap;
  }

  &__hash {
    display: flex;
    flex-direction: column;
    gap: 4px;
    font-size: 9px;

    code {
      font-family: $font-mono;
      font-size: 9px;
      letter-spacing: 0.08em;
      color: rgba($color-gold, 0.65);
      word-break: break-all;
    }
  }

  &__hash-key {
    color: $color-text-faint;
    letter-spacing: 0.1em;
  }

  &__bar {
    height: 3px;
    background: rgba($color-gold, 0.12);
    overflow: hidden;
  }

  &__bar-fill {
    position: relative;
    height: 100%;
    background: linear-gradient(90deg, $color-gold-dark, $color-gold-light);
    transition: width 0.08s linear;
    box-shadow: 0 0 12px rgba($color-gold, 0.45);
    overflow: hidden;
  }

  &__bar-glow {
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.35), transparent);
    animation: contact-bar-shimmer 1.2s ease-in-out infinite;
  }

  &__hops {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }

  &__hop {
    font-size: 8px;
    letter-spacing: 0.1em;
    padding: 3px 6px;
    border: 1px solid rgba($color-gold, 0.12);
    color: rgba($color-text-faint, 0.85);
    transition: color 0.2s ease, border-color 0.2s ease, background 0.2s ease;

    &--active {
      color: rgba($color-gold-light, 0.95);
      border-color: rgba($color-gold, 0.45);
      background: rgba($color-gold, 0.1);
      box-shadow: 0 0 10px rgba($color-gold, 0.12);
    }

    &--done {
      color: rgba($color-gold, 0.65);
      border-color: rgba($color-gold, 0.28);
    }
  }

  &__telemetry {
    display: flex;
    flex-wrap: wrap;
    gap: $space-3;
    font-size: 8px;
    letter-spacing: 0.1em;
    color: rgba($color-gold, 0.6);
  }

  &__route {
    font-size: 9px;
    letter-spacing: 0.12em;
    color: rgba($color-gold, 0.55);
    margin: 0;
  }

  &__packets {
    position: relative;
    height: 18px;
    overflow: hidden;
  }

  &__packet {
    position: absolute;
    left: -10%;
    top: 2px;
    font-size: 8px;
    letter-spacing: 0.14em;
    color: rgba($color-gold-light, 0.85);
    animation: contact-pkt-fly 1.4s linear infinite;
  }

  &__result {
    display: flex;
    flex-direction: column;
    gap: $space-3;
    padding: $space-5;
    border: 1px solid rgba($color-gold, 0.2);
    text-align: center;

    &--ok {
      border-color: rgba($color-gold, 0.45);
      background: rgba($color-gold, 0.06);
      box-shadow: 0 0 24px rgba($color-gold, 0.08);
    }

    &--err {
      border-color: rgba($color-accent-alt, 0.45);
      background: rgba($color-accent-alt, 0.06);
    }
  }

  &__result-code {
    font-size: 10px;
    letter-spacing: 0.14em;
    color: rgba($color-gold, 0.7);

    .contact-transmit__result--err & {
      color: rgba($color-accent-alt, 0.85);
    }
  }

  &__result-text {
    margin: 0;
    font-family: $font-body;
    font-size: $text-base;
    line-height: $leading-relaxed;
    color: $color-text;

    .contact-transmit__result--ok & {
      color: $color-gold-light;
    }

    .contact-transmit__result--err & {
      color: rgba($color-accent-alt, 0.95);
    }
  }
}

.contact-terminal__feedback {
  grid-column: 1 / -1;
  margin: 0;
  padding: $space-3 $space-4;
  font-size: $text-sm;
  letter-spacing: 0.04em;
  border-left: 2px solid transparent;

  &--ok {
    color: $color-gold-light;
    background: rgba($color-gold, 0.06);
    border-left-color: $color-gold;
  }

  &--err {
    color: rgba($color-accent-alt, 0.95);
    background: rgba($color-accent-alt, 0.06);
    border-left-color: $color-accent-alt;
  }
}

.contact-tx-enter-active,
.contact-tx-leave-active {
  transition: opacity 0.35s $ease-out-expo, transform 0.35s $ease-out-expo;
}

.contact-tx-enter-from,
.contact-tx-leave-to {
  opacity: 0;
  transform: translateY(8px);
}

@keyframes contact-pkt-fly {
  from { left: -8%; opacity: 0; }
  10% { opacity: 1; }
  90% { opacity: 1; }
  to { left: 108%; opacity: 0; }
}

@keyframes contact-blk-pulse {
  from { opacity: 0.55; }
  to { opacity: 1; }
}

@keyframes contact-tx-scan {
  from { background-position: 0 -100%; }
  to { background-position: 0 100%; }
}

@keyframes contact-bar-shimmer {
  from { transform: translateX(-120%); }
  to { transform: translateX(220%); }
}

@keyframes availability-ping {
  0% { box-shadow: 0 0 0 0 rgba(76, 175, 80, 0.45); }
  70% { box-shadow: 0 0 0 8px rgba(76, 175, 80, 0); }
  100% { box-shadow: 0 0 0 0 rgba(76, 175, 80, 0); }
}

// Compact terminal page, as before the lead-generation revision.
.contact-journey {
  min-height: 100vh;
  background: radial-gradient(ellipse at 76% 16%, rgba($color-gold, .075), transparent 38rem), linear-gradient(180deg, $color-bg, $color-bg-alt);
  &__hero { min-height: 56svh; padding: clamp(136px, 18vh, 176px) 0 clamp(42px, 7vh, 72px); }
  &__hero-inner { max-width: 1040px; padding-inline: max(24px, calc((100vw - 1200px) / 2)); }
  &__heading { margin-block: $space-4; }
  &__intro { max-width: 48ch; }
}
.contact-page {
  &__hero-contact { display: flex; flex-wrap: wrap; align-items: baseline; gap: $space-3 $space-5; margin-top: $space-4; }
  &__email { color: $color-gold-light; font-size: $text-lg; }
  &__response { color: $color-text-muted; }
  &__form-section { position: relative; padding-top: 0; padding-bottom: clamp(64px, 10vh, 112px); }
}
.contact-terminal {
  max-width: 1040px;
  background: rgba($color-bg-alt, .88);
  &__body { gap: clamp($space-5, 4vw, $space-8); padding: clamp($space-5, 4vw, $space-8); @media(min-width:768px) { grid-template-columns: minmax(0,.85fr) minmax(0,1.15fr); align-items: start; } }
  &__heading { max-width: 12ch; }
  &__privacy { max-width: 38ch; color: $color-text-muted; font-size: $text-sm; line-height: $leading-relaxed; }
  &__captcha { margin-top: $space-2; }
  &__field :is(input,textarea):focus-visible { outline: 2px solid $color-gold; outline-offset: 3px; }
}
@media(max-width:767px) {
  .contact-journey__hero { min-height: 0; padding: 128px 0 $space-8; }
  .contact-journey__hero-inner { padding-inline: 20px; }
  .contact-terminal__body { grid-template-columns: 1fr; }
}

</style>
