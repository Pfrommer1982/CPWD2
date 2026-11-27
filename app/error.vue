<script setup lang="ts">
import type { NuxtError } from '#app'
import { ERROR_PAGE_COPY } from '~/data/errorCopy'
import { LANGUAGE_COOKIE, countryLocale, localizedPagePath, supportedLocale, type SiteLocale } from '~~/shared/utils/siteLocale'

const props = defineProps<{ error: NuxtError }>()
const nuxtApp = useNuxtApp()
const statusCode = computed(() => {
  const code = Number(props.error.statusCode ?? props.error.status ?? 500)
  return Number.isInteger(code) && code >= 400 && code <= 599 ? code : 500
})

// The error view is outside app.vue and must not require a working router or i18n plugin.
const originalUrl = import.meta.server
  ? nuxtApp.ssrContext?.url || nuxtApp.payload.path || '/'
  : window.location.href
const queryLanguage = new URL(originalUrl, 'https://cpwd.nl').searchParams.get('lang')
const preference = useCookie<string | null>(LANGUAGE_COOKIE)
const headers = useRequestHeaders(['x-vercel-ip-country', 'cf-ipcountry'])
const automatic = useState<SiteLocale>('site-country-language', () => countryLocale(headers['x-vercel-ip-country'] || headers['cf-ipcountry']))
const errorLanguage = useState<SiteLocale>('site-error-language', () => automatic.value)
if (import.meta.server || !nuxtApp.isHydrating) {
  const currentLanguage = import.meta.client ? supportedLocale(unref(nuxtApp.$i18n?.locale)) : null
  errorLanguage.value = supportedLocale(queryLanguage) || supportedLocale(preference.value) || currentLanguage || automatic.value
}
const copy = computed(() => ERROR_PAGE_COPY[errorLanguage.value])
const message = computed(() => statusCode.value === 404 ? copy.value.notFound : copy.value.interrupted)
const homeHref = computed(() => localizedPagePath('/', errorLanguage.value))
const workHref = computed(() => localizedPagePath('/work', errorLanguage.value))
const contactHref = computed(() => localizedPagePath('/contact', errorLanguage.value))

if (import.meta.server) {
  setResponseStatus(statusCode.value)
  useResponseHeader('x-robots-tag').value = 'noindex, nofollow'
  useResponseHeader('cache-control').value = 'private, no-store'
}
useHead(() => ({
  htmlAttrs: { lang: errorLanguage.value },
  title: `${statusCode.value} — ${message.value.title} | CPWD`,
  meta: [
    { name: 'robots', content: 'noindex, nofollow' },
    { name: 'description', content: message.value.body },
  ],
}))
</script>

<template>
  <div class="error-page">
    <header class="error-page__header container">
      <a :href="homeHref" class="error-page__brand" :aria-label="`CPWD — ${copy.home}`">
        <UiAppLogo :height="40" />
      </a>
      <span class="error-page__header-code" aria-hidden="true">CPWD / HTTP {{ statusCode }}</span>
    </header>

    <main class="error-page__main container">
      <div class="lost-route" aria-hidden="true">
        <div class="lost-route__register"><span>R / {{ statusCode }}</span><span>+</span></div>
        <span class="lost-route__number">{{ statusCode }}</span>
        <svg class="lost-route__signal" viewBox="0 0 600 280" fill="none">
          <path class="lost-route__construction" d="M20 140H580M300 16V264M32 24H568V256H32Z" />
          <path class="lost-route__line lost-route__line--in" d="M20 216H108L146 178H226V140H260" />
          <path class="lost-route__line lost-route__line--out" d="M340 140H382V98H454L494 58H580" />
          <path class="lost-route__gap" d="M270 140H330" />
          <path class="lost-route__break" d="M287 127L313 153M313 127L287 153" />
          <rect class="lost-route__terminal" x="253" y="133" width="14" height="14" />
          <rect class="lost-route__terminal" x="333" y="133" width="14" height="14" />
          <path class="lost-route__ticks" d="M20 206V226M580 48V68M20 24V44M20 24H40M580 256V236M580 256H560" />
        </svg>
        <div class="lost-route__footer"><span>{{ message.signal }}</span><span>— / —</span></div>
      </div>

      <section class="error-page__copy" aria-labelledby="error-title">
        <p class="error-page__status">HTTP {{ statusCode }} <span aria-hidden="true">/</span> CPWD</p>
        <h1 id="error-title">{{ message.title }}</h1>
        <p class="error-page__body">{{ message.body }}</p>
        <!-- Real document links recover even when the router or another plugin caused the error. -->
        <nav class="error-page__actions" :aria-label="copy.navigation">
          <a :href="homeHref" class="btn-primary">{{ copy.home }} <span aria-hidden="true">↗</span></a>
          <a :href="workHref" class="error-page__work">{{ copy.work }} <span aria-hidden="true">→</span></a>
        </nav>
      </section>
    </main>

    <footer class="error-page__footer container">
      <span>CPWD / WEB DEVELOPMENT</span>
      <a :href="contactHref">{{ copy.contact }} <span aria-hidden="true">↗</span></a>
    </footer>
  </div>
</template>

<style lang="scss" scoped>
.error-page {
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  background: $color-bg;
  color: $color-text;

  &__header { display: flex; align-items: center; justify-content: space-between; gap: 24px; padding-block: 28px; }
  &__brand { display: inline-flex; align-items: center; min-width: 44px; min-height: 44px; }
  &__header-code { font: normal $text-xs $font-mono; color: $color-text-muted; letter-spacing: .12em; }
  &__main { flex: 1; display: grid; grid-template-columns: 1.12fr 1fr; align-items: center; gap: clamp(40px, 6vw, 88px); padding-block: 56px 72px; }
  &__copy { min-width: 0; padding-bottom: 8px; }
  &__status { display: flex; align-items: center; gap: 16px; font: normal $text-xs $font-mono; color: $color-gold-light; letter-spacing: .12em; margin-bottom: 24px; }
  &__status > span { color: $color-text-muted; }
  h1 { @include type-section-title; max-width: 16ch; text-wrap: balance; }
  &__body { @include type-lead-copy; color: $color-text-muted; max-width: 37ch; margin-top: 24px; }
  &__actions { display: flex; flex-direction: column; align-items: flex-start; gap: 16px; margin-top: 32px; }
  &__actions .btn-primary { display: inline-flex; align-items: center; justify-content: space-between; gap: 32px; min-height: 48px; }
  &__work { display: inline-flex; align-items: center; justify-content: space-between; gap: 32px; min-height: 44px; padding-block: 8px; text-decoration: underline; text-underline-offset: 5px; }
  &__work:hover { color: $color-gold-light; }
  &__footer { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px 24px; padding-block: 20px; border-top: 1px solid $color-border-hover; font: normal $text-xs $font-mono; color: $color-text-muted; }
  &__footer > span { letter-spacing: .08em; }
  &__footer a { display: inline-flex; align-items: center; gap: 16px; min-height: 44px; padding-block: 8px; color: $color-text; }
  &__footer a:hover { color: $color-gold-light; }
  a:focus-visible { outline: 1px solid $color-gold-light; outline-offset: 5px; }
  &__brand :deep(.dot-ring) { animation: none; opacity: .35; transform: scale(1.6); }
}
.lost-route {
  position: relative;
  width: 100%;
  min-width: 0;
  padding-block: 20px;
  background-image: linear-gradient(rgba($color-gold, .045) 1px, transparent 1px), linear-gradient(90deg, rgba($color-gold, .045) 1px, transparent 1px);
  background-size: 32px 32px;
  &__register, &__footer { display: flex; align-items: center; justify-content: space-between; position: relative; z-index: 1; color: $color-text-muted; font: normal $text-xs $font-mono; letter-spacing: .12em; }
  &__register { padding: 0 16px; }
  &__register > span:last-child { color: $color-gold-light; font-size: 24px; line-height: 1; }
  &__number { position: relative; display: block; z-index: 1; color: $color-text; font-family: $font-display; font-weight: 300; font-size: clamp(180px, 25vw, 350px); line-height: .96; letter-spacing: -.065em; padding-block: 16px 24px; text-align: center; }
  &__number::after { content: ''; position: absolute; left: 10%; right: 10%; bottom: 12%; height: 18px; background: $color-bg; border-block: 1px solid rgba($color-gold-light, .18); transform: skewY(-8deg); }
  &__signal { position: relative; display: block; width: 100%; height: auto; margin-top: -60px; }
  &__construction { stroke: rgba($color-gold-light, .13); stroke-width: 1; stroke-dasharray: 2 8; }
  &__line { stroke: $color-gold-light; stroke-width: 1.5; stroke-dasharray: 500; stroke-dashoffset: 0; animation: lost-route-connect 2.4s $ease-out-expo both; }
  &__line--out { animation-delay: .6s; }
  &__gap { stroke: rgba($color-gold-light, .35); stroke-width: 1; stroke-dasharray: 2 6; }
  &__break { stroke: $color-gold-light; stroke-width: 1.5; }
  &__terminal { fill: $color-bg; stroke: $color-gold-light; stroke-width: 1; }
  &__ticks { stroke: rgba($color-gold-light, .65); stroke-width: 1; }
  &__footer { margin-top: -8px; padding: 16px; border-top: 1px solid $color-border-hover; }
}
@keyframes lost-route-connect { from { stroke-dashoffset: 500; } to { stroke-dashoffset: 0; } }
@media (max-width: 800px) {
  .error-page {
    &__header { padding-block: 20px; }
    &__main { grid-template-columns: 1fr; gap: 32px; padding-block: 24px 48px; }
    &__copy { max-width: 600px; }
    h1 { max-width: 22ch; }
    &__body { max-width: 48ch; margin-top: 16px; }
    &__status { margin-bottom: 16px; }
    &__actions { margin-top: 24px; gap: 8px; }
    &__footer { padding-block: 16px; }
  }
  .lost-route { max-width: 560px; margin-inline: auto; padding-top: 8px; }
  .lost-route__number { font-size: clamp(180px, 45vw, 300px); padding-block: 4px 0; }
  .lost-route__signal { margin-top: -50px; max-height: 180px; }
  .lost-route__footer { padding-block: 12px; }
}
@media (max-width: 440px) {
  .error-page { &__main { gap: 24px; padding-top: 12px; } &__header-code { font-size: 10px; } }
  .lost-route__number { font-size: 180px; }
  .lost-route__signal { margin-top: -44px; }
  .lost-route__footer { font-size: 10px; }
}
@media (prefers-reduced-motion: reduce) { .lost-route__line { animation: none; } }
</style>
