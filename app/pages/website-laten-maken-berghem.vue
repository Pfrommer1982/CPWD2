<script setup lang="ts">
import { WORK_AREA_RADIUS_KM, WORK_AREA_TOWNS } from '~/data/workArea'
import { PROJECT_PRICING } from '~/data/projectPricing'
import { getFeaturedProjects, getProjectText } from '~/data/projects'
import { localizedPagePath } from '~~/shared/utils/siteLocale'

const copy = useSectionTranslations('localWebsite')
const { locale } = useI18n()
const localePath = useLocalePath()
const imageKit = useImageKit()
const config = useRuntimeConfig()
const siteUrl = (config.public.siteUrl as string).replace(/\/$/, '')
const towns = WORK_AREA_TOWNS
const work = getFeaturedProjects()
const options = ['one-page', 'business', 'webshop'] as const
const stepKeys = ['brief', 'quote', 'build'] as const
const questionKeys = ['start', 'existing', 'distance'] as const
const money = (amount: number) => new Intl.NumberFormat(locale.value === 'nl' ? 'nl-NL' : 'en-GB', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 }).format(amount)
const heroLines = computed(() => [copy.t('heroLine'), { text: 'Berghem', accent: true }])

useSeo(computed(() => ({
  title: copy.t('seoTitle'), description: copy.t('seoDescription'),
  breadcrumbs: [{ name: 'CPWD', path: '/' }, { name: copy.t('heading'), path: '/website-laten-maken-berghem' }],
})))
const service = computed(() => ({
  '@context': 'https://schema.org', '@type': 'Service',
  name: copy.t('heading'), description: copy.t('seoDescription'),
  url: `${siteUrl}${localizedPagePath('/website-laten-maken-berghem', locale.value === 'nl' ? 'nl' : 'en')}`,
  provider: { '@id': `${siteUrl}/#organization` },
  areaServed: towns.map(name => ({ '@type': 'Place', name })),
}))
</script>

<template>
  <div class="local-website">
    <SeoJsonLd id="regional-website-service" :data="service" />
    <header class="local-website__hero" data-page-hero>
      <div class="container local-website__hero-layout">
        <div class="local-website__hero-copy">
          <p class="section-label">{{ copy.t('label') }}</p>
          <UiStaggeredHeroTitle :lines="heroLines" :aria-label="copy.t('heading')" class="local-website__title" />
          <p class="local-website__lead">{{ copy.t('intro') }}</p>
          <div class="local-website__hero-actions">
            <NuxtLink :to="localePath('/contact')" class="btn-primary" @click="trackSiteAction('local_contact')">{{ copy.t('contact') }}</NuxtLink>
            <a href="#regional-offer" class="local-website__text-link">{{ copy.t('prices') }} <span aria-hidden="true">↓</span></a>
          </div>
          <p class="local-website__hero-note"><span aria-hidden="true">↳</span> {{ copy.t('heroNote') }}</p>
        </div>
        <RegionalCoverageDiagram />
      </div>
    </header>

    <section class="section local-website__area" aria-labelledby="regional-area-heading">
      <div class="container local-website__area-layout">
        <header class="local-website__area-head">
          <p class="section-label">{{ copy.t('areaLabel', { radius: WORK_AREA_RADIUS_KM }) }}</p>
          <h2 id="regional-area-heading">{{ copy.t('areaHeading') }}</h2>
          <p>{{ copy.t('areaBody', { radius: WORK_AREA_RADIUS_KM }) }}</p>
          <div class="local-website__radius" aria-hidden="true"><span>{{ WORK_AREA_RADIUS_KM }}</span><span>KM<br><i>↗</i></span></div>
        </header>
        <div class="local-website__register">
          <div class="local-website__register-head"><span>{{ copy.t('registerLabel') }}</span><span aria-hidden="true">CPWD / NL</span></div>
          <ul class="local-website__towns">
            <li v-for="(town, index) in towns" :key="town"><span aria-hidden="true">{{ String(index + 1).padStart(2, '0') }}</span>{{ town }}</li>
          </ul>
          <p class="local-website__remote"><span aria-hidden="true">↗</span>{{ copy.t('remote') }}</p>
        </div>
      </div>
    </section>

    <section id="regional-offer" class="section local-website__offer" aria-labelledby="regional-offer-heading">
      <div class="container">
        <header class="local-website__section-head">
          <div><p class="section-label">{{ copy.t('offerLabel') }}</p><h2 id="regional-offer-heading">{{ copy.t('offerHeading') }}</h2></div>
          <span class="local-website__document-mark" aria-hidden="true">01—03 / SPEC</span>
        </header>
        <div class="local-website__options">
          <article v-for="(option, index) in options" :key="option" class="local-website__option">
            <div class="local-website__option-register"><span>0{{ index + 1 }}</span><span aria-hidden="true">{{ option === 'one-page' ? 'SINGLE' : option === 'business' ? 'MULTI' : 'SHOP' }} / WEB</span></div>
            <div class="local-website__miniature" :data-option="option" aria-hidden="true">
              <div class="local-website__mini-browser"><span /><span /><span /></div>
              <div class="local-website__mini-nav"><b>CPWD</b><span /><span /></div>
              <div class="local-website__mini-feature"><span /><span /><span /></div>
              <div class="local-website__mini-modules"><span /><span /><span /><span /><span /><span /></div>
              <div class="local-website__mini-page" />
            </div>
            <h3>{{ copy.t(`options.${option}.title`) }}</h3>
            <p>{{ copy.t(`options.${option}.body`) }}</p>
            <div class="local-website__option-footer">
              <p class="local-website__price">{{ copy.t('from', { price: money(PROJECT_PRICING.types[option].base) }) }}</p>
              <NuxtLink :to="{ path: localePath('/contact'), query: { package: option } }" class="local-website__text-link" @click="trackSiteAction('local_contact')">{{ copy.t('discuss') }} <span aria-hidden="true">↗</span></NuxtLink>
            </div>
          </article>
        </div>
        <p class="local-website__note">{{ copy.t('priceNote', { form: money(PROJECT_PRICING.features['contact-form'].price), hosting: money(PROJECT_PRICING.hosting.cpwd) }) }} <NuxtLink :to="localePath('/project-estimator')">{{ copy.t('prices') }}</NuxtLink></p>
      </div>
    </section>

    <section class="section local-website__process" aria-labelledby="regional-process-heading">
      <div class="container local-website__split">
        <header><p class="section-label">{{ copy.t('processLabel') }}</p><h2 id="regional-process-heading">{{ copy.t('processHeading') }}</h2><p class="local-website__process-note">{{ copy.t('processNote') }}</p><NuxtLink :to="localePath('/contact')" class="local-website__text-link" @click="trackSiteAction('local_contact')">{{ copy.t('contact') }} <span aria-hidden="true">↗</span></NuxtLink></header>
        <ol class="local-website__steps">
          <li v-for="(key, index) in stepKeys" :key="key">
            <span class="local-website__step-number" aria-hidden="true">0{{ index + 1 }}</span>
            <div><h3>{{ copy.t(`steps.${key}.title`) }}</h3><p>{{ copy.t(`steps.${key}.body`) }}</p></div>
            <span class="local-website__step-corner" aria-hidden="true">┐</span>
          </li>
        </ol>
      </div>
    </section>

    <section class="section local-website__work" aria-labelledby="regional-work-heading">
      <div class="container">
        <header class="local-website__section-head"><div><p class="section-label">{{ copy.t('workLabel') }}</p><h2 id="regional-work-heading">{{ copy.t('workHeading') }}</h2></div><NuxtLink :to="localePath('/work')" class="local-website__text-link">{{ copy.t('allWork') }} <span aria-hidden="true">↗</span></NuxtLink></header>
        <div class="local-website__projects">
          <article v-for="(project, index) in work" :key="project.slug">
            <NuxtLink :to="localePath(`/work/${project.slug}`)" class="local-website__project-link" data-cursor="view" :aria-label="`${copy.t('viewProject')}: ${project.title}`">
              <div class="local-website__project-register"><span aria-hidden="true">0{{ index + 1 }} / CPWD</span><span>{{ getProjectText(project.category, locale) }}</span></div>
              <div class="local-website__project-media"><img :src="imageKit.thumbnail(project.heroImage || project.thumbnail, 1000, 700)" :srcset="imageKit.srcset(project.heroImage || project.thumbnail)" :alt="project.title" sizes="(max-width: 767px) calc(100vw - 40px), 50vw" loading="lazy" width="1000" height="700"><span class="local-website__project-arrow" aria-hidden="true">↗</span></div>
              <div class="local-website__project-copy"><h3>{{ project.title }}</h3><p>{{ getProjectText(project.subtitle, locale) }}</p><span class="local-website__project-cta">{{ copy.t('viewProject') }} <span aria-hidden="true">→</span></span></div>
            </NuxtLink>
          </article>
        </div>
      </div>
    </section>

    <section class="section local-website__questions" aria-labelledby="regional-questions-heading">
      <div class="container local-website__split">
        <header><p class="section-label">{{ copy.t('questionsLabel') }}</p><h2 id="regional-questions-heading">{{ copy.t('questionsHeading') }}</h2></header>
        <div class="local-website__faq-list">
          <details v-for="(key, index) in questionKeys" :key="key">
            <summary><span class="local-website__question-number" aria-hidden="true">0{{ index + 1 }}</span><span>{{ copy.t(`questions.${key}.q`) }}</span><span class="local-website__question-toggle" aria-hidden="true">+</span></summary>
            <p>{{ copy.t(`questions.${key}.a`) }}</p>
          </details>
        </div>
      </div>
    </section>
  </div>
</template>

<style lang="scss" scoped>
.local-website {
  overflow: clip;
  h2 { @include type-section-title; max-width: 23ch; margin-bottom: $space-6; }
  h3 { @include type-card-title; margin-bottom: $space-3; }
  p { @include type-body-copy; color: $color-text-muted; }
  .section-label { @include type-action-label; color: $color-gold-light; margin-bottom: $space-4; }
  &__hero { position: relative; padding-block: clamp(132px, 18vh, 176px) 96px; border-bottom: 1px solid $color-border; }
  &__hero::before { content: ''; position: absolute; left: var(--site-inset); top: 0; bottom: 0; width: 1px; background: linear-gradient(transparent 60%, rgba($color-gold-light, .15)); pointer-events: none; }
  &__hero-layout { display: grid; grid-template-columns: 1.03fr 1fr; align-items: center; gap: clamp(32px, 5vw, 72px); }
  &__hero-copy { min-width: 0; }
  &__title { @include type-page-title; font-size: clamp(3rem, 5vw + .3rem, 5rem); max-width: 16ch; }
  &__lead { @include type-lead-copy; margin-block: $space-6; max-width: 49ch; }
  &__hero-actions { display: flex; align-items: center; flex-wrap: wrap; gap: $space-4 $space-5; }
  &__hero-note { margin-top: $space-4; font-size: $text-sm !important; }
  &__hero-note > span { color: $color-gold-light; margin-right: 6px; }
  &__text-link { display: inline-flex; align-items: center; gap: 16px; min-height: 44px; padding-block: 8px; color: $color-gold-light; text-decoration: underline; text-underline-offset: 5px; line-height: 1.5; }
  &__text-link > span { text-decoration: none; }
  a:focus-visible, summary:focus-visible { outline: 1px solid $color-gold-light; outline-offset: 6px; }
  &__area { background: $color-bg-alt; }
  &__area-layout { display: grid; grid-template-columns: .9fr 1.1fr; gap: clamp(40px, 7vw, 96px); }
  &__area-head > p:not(.section-label) { max-width: 42ch; }
  &__radius { display: flex; align-items: flex-end; gap: 12px; margin-top: 32px; color: rgba($color-gold-light, .55); }
  &__radius > span:first-child { font: 300 clamp(100px, 11vw, 160px)/.8 $font-display; letter-spacing: -.06em; }
  &__radius > span:last-child { font: $text-sm $font-mono; color: $color-text-muted; letter-spacing: .1em; }
  &__radius i { font-size: 32px; font-style: normal; color: $color-gold-light; }
  &__register { min-width: 0; }
  &__register-head { display: flex; justify-content: space-between; gap: 16px; padding-block: 16px; border-block: 1px solid $color-border-hover; color: $color-text-muted; font: $text-xs $font-mono; letter-spacing: .1em; text-transform: uppercase; }
  &__register-head > span:last-child { white-space: nowrap; color: $color-gold-light; }
  &__towns { display: grid; grid-template-columns: 1fr 1fr; gap: 0 24px; padding: 12px 0; list-style: none; margin: 0; }
  &__towns li { display: flex; gap: 12px; align-items: baseline; min-width: 0; padding-block: 8px; color: $color-text; font-size: $text-sm; }
  &__towns li > span { font: $text-xs $font-mono; color: $color-gold-light; }
  &__remote { display: flex; gap: 12px; padding-top: 20px; border-top: 1px solid $color-border-hover; font-size: $text-sm !important; }
  &__remote > span { color: $color-gold-light; }
  &__offer { scroll-margin-top: 96px; }
  &__section-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; margin-bottom: 48px; }
  &__section-head h2 { margin-bottom: 0; }
  &__document-mark { flex-shrink: 0; font: $text-xs $font-mono; color: $color-text-muted; letter-spacing: .1em; padding-bottom: 8px; }
  &__options { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 1px solid $color-border-hover; }
  &__option { min-width: 0; padding: 0 24px 24px; display: flex; flex-direction: column; border-right: 1px solid $color-border-hover; }
  &__option:first-child { padding-left: 0; }
  &__option:last-child { padding-right: 0; border-right: 0; }
  &__option-register { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding-top: 20px; color: $color-text-muted; font: $text-xs $font-mono; letter-spacing: .08em; }
  &__option-register > span:first-child { color: $color-gold-light; font-size: $text-sm; }
  &__miniature { width: 154px; height: 122px; border: 1px solid rgba($color-gold-light, .34); background: $color-bg-alt; margin-block: 32px; position: relative; }
  &__mini-browser { display: flex; align-items: center; gap: 3px; height: 13px; padding-inline: 6px; border-bottom: 1px solid $color-border-hover; }
  &__mini-browser > span { width: 2px; height: 2px; background: $color-text-muted; }
  &__mini-nav { display: flex; align-items: center; gap: 7px; margin: 9px 10px; }
  &__mini-nav b { margin-right: auto; font: 6px $font-mono; color: $color-gold-light; letter-spacing: 1px; }
  &__mini-nav > span { width: 12px; height: 1px; background: rgba($color-text, .4); }
  &__mini-feature { display: grid; gap: 5px; margin: 0 10px; }
  &__mini-feature > span { height: 3px; width: 60%; background: rgba($color-text, .6); }
  &__mini-feature > span:nth-child(2) { width: 42%; }
  &__mini-feature > span:nth-child(3) { width: 32%; height: 8px; background: rgba($color-gold-light, .45); margin-top: 3px; }
  &__mini-modules { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin: 10px; }
  &__mini-modules > span { height: 17px; border: 1px solid $color-border-hover; background: rgba($color-gold, .05); }
  &__mini-modules > span:nth-child(n+4) { display: none; }
  &__mini-page { display: none; }
  &__miniature[data-option='business'] { margin-left: 8px; }
  &__miniature[data-option='business']::before, &__miniature[data-option='business']::after { content: ''; position: absolute; inset: -5px 5px 5px -5px; border: 1px solid rgba($color-gold-light, .16); pointer-events: none; }
  &__miniature[data-option='business']::after { inset: -9px 9px 9px -9px; }
  &__miniature[data-option='webshop'] .local-website__mini-feature { display: none; }
  &__miniature[data-option='webshop'] .local-website__mini-modules { margin-top: 16px; }
  &__miniature[data-option='webshop'] .local-website__mini-modules > span { display: block; height: 23px; background: linear-gradient(transparent 70%, rgba($color-gold-light, .25) 70%); }
  &__option > p { margin-bottom: 24px; }
  &__option-footer { margin-top: auto; }
  &__price { font: 300 clamp(1.8rem, 3vw, 2.6rem)/1.2 $font-display !important; color: $color-text !important; margin-bottom: 12px; }
  &__option-footer a { font-size: $text-sm; }
  &__note { margin-top: 28px; padding-top: 24px; border-top: 1px solid $color-border-hover; max-width: 90ch; font-size: $text-sm !important; }
  &__note a { display: inline-flex; align-items: center; min-height: 44px; color: $color-gold-light; text-decoration: underline; text-underline-offset: 4px; }
  &__process { background: $color-bg-alt; border-block: 1px solid $color-border; }
  &__split { display: grid; grid-template-columns: .9fr 1.1fr; gap: clamp(40px, 7vw, 96px); }
  &__process-note { max-width: 38ch; margin-bottom: 20px; }
  &__steps { list-style: none; margin: 0; padding: 0; }
  &__steps li { display: grid; grid-template-columns: 40px 1fr 20px; gap: 20px; border-top: 1px solid $color-border-hover; padding: 24px 0 28px; }
  &__step-number { color: $color-gold-light; font: $text-sm $font-mono; padding-top: 7px; }
  &__step-corner { color: $color-text-muted; font: 22px $font-mono; }
  &__project-register { display: flex; justify-content: space-between; gap: 16px; padding-block: 16px; border-top: 1px solid $color-border-hover; color: $color-text-muted; font: $text-xs $font-mono; letter-spacing: .06em; }
  &__project-register > span:last-child { text-align: right; }
  &__projects { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }
  &__project-link { display: block; }
  &__project-media { position: relative; overflow: hidden; aspect-ratio: 1.45; background: $color-bg-alt; border: 1px solid $color-border-hover; }
  &__project-media img { display: block; width: 100%; height: 100%; object-fit: cover; transition: transform .7s $ease-out-expo, filter .7s; filter: saturate(.65); }
  &__project-arrow { position: absolute; right: 0; bottom: 0; display: grid; place-items: center; width: 48px; height: 48px; background: $color-bg; color: $color-gold-light; font-size: 24px; }
  &__project-copy { padding-top: 24px; }
  &__project-copy h3 { font-size: $text-2xl; margin-bottom: 8px; }
  &__project-copy p { max-width: 48ch; }
  &__project-cta { display: inline-flex; align-items: center; gap: 24px; min-height: 44px; margin-top: 12px; font: $text-xs $font-mono; letter-spacing: .08em; color: $color-gold-light; text-transform: uppercase; }
  &__project-link:hover img, &__project-link:focus-visible img { transform: scale(1.025); filter: saturate(1); }
  &__questions { background: $color-bg-alt; border-top: 1px solid $color-border; }
  &__faq-list { border-top: 1px solid $color-border-hover; }
  &__faq-list details { border-bottom: 1px solid $color-border-hover; }
  &__faq-list summary { display: grid; grid-template-columns: 26px 1fr 18px; align-items: start; gap: 16px; padding: 24px 0; cursor: pointer; list-style: none; font: 400 $text-lg/1.5 $font-display; color: $color-text; }
  &__faq-list summary::-webkit-details-marker { display: none; }
  &__question-number { font: $text-xs $font-mono; color: $color-gold-light; padding-top: 6px; }
  &__question-toggle { font: 24px/1 $font-mono; color: $color-gold-light; transition: transform .25s ease; }
  &__faq-list details[open] .local-website__question-toggle { transform: rotate(45deg); }
  &__faq-list details p { padding: 0 34px 24px 42px; }
  @media(max-width: 1000px) {
    &__hero-layout { gap: 32px; }
    &__title { font-size: clamp(3rem, 5.3vw, 4.5rem); }
    &__area-layout, &__split { gap: 40px; }
    &__option { padding-inline: 18px; }
  }
  @media(max-width: 800px) {
    &__hero { padding-block: 132px 64px; }
    &__hero-layout { grid-template-columns: 1fr; gap: 48px; }
    &__hero-copy { max-width: 620px; }
    &__title { font-size: clamp(3rem, 8vw, 4.8rem); max-width: 18ch; }
    &__hero-layout > figure { max-width: 560px; width: 100%; }
    &__area-layout, &__split { grid-template-columns: 1fr; gap: 40px; }
    &__radius { margin-top: 24px; }
    &__radius > span:first-child { font-size: 100px; }
    &__section-head { align-items: flex-start; flex-direction: column; margin-bottom: 32px; gap: 16px; }
    &__options { grid-template-columns: 1fr; border-top: 0; }
    &__option, &__option:first-child, &__option:last-child { display: grid; grid-template-columns: 126px 1fr; gap: 0 24px; padding: 24px 0 32px; border-right: 0; border-top: 1px solid $color-border-hover; }
    &__option-register { grid-column: 1/-1; padding-top: 0; margin-bottom: 24px; }
    &__miniature { grid-row: 2/5; width: 120px; height: 116px; margin: 0; }
    &__miniature[data-option='business'] { margin-left: 5px; }
    &__mini-nav { gap: 4px; margin-inline: 8px; }
    &__mini-feature { margin-inline: 8px; }
    &__mini-modules { margin-inline: 8px; gap: 4px; }
    &__option h3 { margin-top: -4px; }
    &__option > p { margin-bottom: 20px; }
    &__option-footer { grid-column: 2; }
    &__price { font-size: 1.9rem !important; }
    &__note { margin-top: 0; }
    &__projects { gap: 32px; }
    &__project-register { align-items: flex-start; flex-direction: column; gap: 7px; }
    &__project-register > span:last-child { text-align: left; }
  }
  @media(max-width: 560px) {
    &__towns { gap: 0 16px; }
    &__towns li { gap: 8px; font-size: .8rem; }
    &__towns li > span { font-size: 10px; }
    &__option, &__option:first-child, &__option:last-child { grid-template-columns: 1fr; }
    &__miniature { grid-row: auto; margin-bottom: 24px; width: 154px; height: 122px; }
    &__option-footer { grid-column: auto; }
    &__projects { grid-template-columns: 1fr; gap: 48px; }
    &__steps li { grid-template-columns: 26px 1fr 16px; gap: 14px; }
    &__faq-list summary { grid-template-columns: 22px 1fr 16px; gap: 12px; }
    &__faq-list details p { padding-left: 34px; padding-right: 0; }
  }
}
@media(prefers-reduced-motion: reduce) { .local-website { &__project-media img, &__question-toggle { transition: none; } } }
</style>
