<script setup lang="ts">
import { PROJECT_PRICING } from '~/data/projectPricing'

definePageMeta({ layout: 'default' })

const copy = useSectionTranslations('projectEstimator')
const seo = useSectionTranslations('seo')
const nav = useSectionTranslations('nav')
const localePath = useLocalePath()
const route = useRoute()
const { locale } = useI18n()
const estimateDetails = ref<HTMLDetailsElement | null>(null)

const pricingOptions = computed(() => [
  { package: 'one-page', id: 'onePage', price: PROJECT_PRICING.types['one-page'].base, featured: false },
  { package: 'business', id: 'business', price: PROJECT_PRICING.types.business.base, featured: true },
  { package: 'webshop', id: 'webshop', price: PROJECT_PRICING.types.webshop.base, featured: false },
  { package: 'portfolio', id: 'portfolio', price: PROJECT_PRICING.types.portfolio.base, featured: false },
  { package: 'webapp', id: 'webapp', price: PROJECT_PRICING.types.webapp.base, featured: false },
])

function formatEuro(value: number) {
  return new Intl.NumberFormat(locale.value === 'en' ? 'en-GB' : 'nl-NL', {
    style: 'currency',
    currency: PROJECT_PRICING.currency,
    maximumFractionDigits: 0,
  }).format(value)
}

function openEstimate() {
  if (!estimateDetails.value) return
  estimateDetails.value.open = true
  nextTick(() => {
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    estimateDetails.value?.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' })
  })
}

onMounted(() => {
  if (route.query.e && estimateDetails.value) estimateDetails.value.open = true
})

useSeo(computed(() => ({
  title: seo.t('projectEstimator.title'),
  description: seo.t('projectEstimator.description'),
  breadcrumbs: [
    { name: 'CPWD', path: '/' },
    { name: nav.t('projectEstimator'), path: '/project-estimator' },
  ],
})))
</script>

<template>
  <div class="project-estimator-page">
    <section class="project-estimator-page__hero section" data-page-hero>
      <div class="container">
        <p class="section-label" data-hero-fade>{{ copy.t('eyebrow') }}</p>
        <UiStaggeredHeroTitle
          :text="copy.t('title')"
          class="project-estimator-page__title"
        />
        <p class="project-estimator-page__lead copy-width" data-hero-fade>{{ copy.t('lead') }}</p>
      </div>
    </section>

    <section class="project-estimator-page__pricing section" aria-labelledby="pricing-heading">
      <div class="container">
        <div class="pricing-intro">
          <p class="pricing-intro__label font-mono">{{ copy.t('pricing.eyebrow') }}</p>
          <h2 id="pricing-heading" class="pricing-intro__title font-display">{{ copy.t('pricing.title') }}</h2>
          <p class="pricing-intro__copy">{{ copy.t('pricing.description') }}</p>
        </div>

        <ol class="pricing-list">
          <li
            v-for="(option, index) in pricingOptions"
            :key="option.id"
            class="pricing-row"
            :class="{ 'pricing-row--featured': option.featured }"
            :style="{ '--row-delay': `${index * 60}ms` }"
          >
            <span class="pricing-row__index font-mono">0{{ index + 1 }}</span>
            <div class="pricing-row__description">
              <h3 class="font-display">{{ copy.t(`pricing.options.${option.id}.title`) }}</h3>
              <p>{{ copy.t(`pricing.options.${option.id}.description`) }}</p>
            </div>
            <div class="pricing-row__amount">
              <span class="font-mono">{{ copy.t('pricing.from') }}</span>
              <strong class="font-display">{{ formatEuro(option.price) }}</strong>
              <NuxtLink :to="{ path: localePath('/contact'), query: { package: option.package } }" class="pricing-row__request" @click="trackSiteAction('pricing_contact')">{{ nav.t('request') }}</NuxtLink>
            </div>
          </li>
        </ol>

        <p class="pricing-note font-mono">
          <span aria-hidden="true">↳</span>
          {{ copy.t('pricing.note', { hosting: formatEuro(PROJECT_PRICING.hosting.cpwd) }) }}
        </p>

        <div class="pricing-actions">
          <NuxtLink :to="localePath('/contact')" class="btn-primary" @click="trackSiteAction('pricing_contact')">{{ copy.t('pricing.contact') }}</NuxtLink>
          <button type="button" class="btn-ghost" aria-controls="price-estimate" @click="openEstimate">
            {{ copy.t('pricing.calculate') }}
            <span aria-hidden="true">↓</span>
          </button>
        </div>

        <details id="price-estimate" ref="estimateDetails" class="pricing-estimate">
          <summary>
            <span class="pricing-estimate__label font-mono">{{ copy.t('pricing.estimateEyebrow') }}</span>
            <span class="pricing-estimate__title font-display">{{ copy.t('pricing.estimateTitle') }}</span>
            <span class="pricing-estimate__description">{{ copy.t('pricing.estimateDescription') }}</span>
            <span class="pricing-estimate__toggle font-mono" aria-hidden="true">+</span>
          </summary>
          <div class="pricing-estimate__content">
            <ProjectEstimatorWizard />
          </div>
        </details>
      </div>
    </section>
  </div>
</template>

<style scoped lang="scss">
.pricing-row__request { text-align: right; max-width: 12ch; display: inline-flex; align-items: center; min-height: 44px; margin-top: $space-3; color: $color-gold-light; text-decoration: underline; text-underline-offset: 4px; font-size: $text-sm; }
.project-estimator-page__hero {
  padding-top: clamp(6.5rem, 12vh, 8.5rem);
  padding-bottom: $space-5;
}

.project-estimator-page__title {
  margin: $space-3 0 $space-3;
  max-width: 16ch;
}

.project-estimator-page__lead {
  margin: 0;
  color: $color-text-muted;
  font-size: $text-lg;
  line-height: $leading-relaxed;
}

.project-estimator-page__pricing {
  padding-top: $space-4;
  padding-bottom: clamp(5rem, 12vh, 8rem);
}

.pricing-intro {
  max-width: 48rem;
  margin-bottom: clamp($space-5, 6vw, $space-6);
}

.pricing-intro__label {
  margin: 0 0 $space-3;
  color: $color-gold-light;
  font-size: .66rem;
  letter-spacing: .14em;
  text-transform: uppercase;
}

.pricing-intro__title {
    @include type-section-title;
  margin: 0;

  text-transform: uppercase;
}

.pricing-intro__copy {
    @include type-lead-copy;
  max-width: 42rem;
  margin: $space-3 0 0;
  color: $color-text-muted;

}

.pricing-list {
  display: grid;
  margin: 0;
  padding: 0;
  border-top: 1px solid $color-border-hover;
  list-style: none;
}

.pricing-row {
  display: grid;
  grid-template-columns: 2.25rem minmax(0, 1fr) auto;
  align-items: center;
  gap: $space-3 $space-4;
  padding: clamp($space-4, 3.2vw, $space-5) $space-3;
  border-bottom: 1px solid $color-border;
  animation: pricing-row-enter .55s $ease-out-expo both;
  animation-delay: var(--row-delay);

  &--featured {
    background: linear-gradient(90deg, rgba($color-comms, .09), transparent 72%);
    box-shadow: inset 3px 0 $color-comms-light;
  }

  &__index {
    align-self: start;
    padding-top: .25rem;
    color: $color-gold-light;
    font-size: .875rem;
  }

  &__description {
    min-width: 0;

    h3 {
    @include type-card-title; margin: 0;   }
    p { max-width: 54ch; margin: $space-2 0 0; color: $color-text-muted; font-size: 1rem; line-height: $leading-relaxed; }
  }

  &__amount {
    display: grid;
    justify-items: end;
    gap: .3rem;
    white-space: normal;

    span { color: $color-text-muted; font-size: .875rem; letter-spacing: .12em; text-transform: uppercase; }
    strong { font-size: clamp(1.5rem, 3vw, 2.25rem); line-height: 1; font-variant-numeric: tabular-nums; }
  }
}

.pricing-note {
  display: flex;
  gap: $space-2;
  margin: $space-4 0 0 2.25rem;
  color: $color-text-muted;
  font-size: .875rem;
  letter-spacing: .035em;
  line-height: 1.6;

  span { color: $color-gold-light; }
}

.pricing-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: $space-3;
  margin: clamp($space-5, 5vw, $space-6) 0 clamp($space-6, 8vw, 5rem);

  .btn-ghost { display: inline-flex; align-items: center; gap: $space-2; }
}

.pricing-estimate {
  border-block: 1px solid $color-border-hover;
  scroll-margin-top: 6rem;

  summary {
    position: relative;
    display: grid;
    grid-template-columns: minmax(0, 1fr) 2rem;
    gap: $space-2 $space-4;
    padding: $space-5 0;
    cursor: pointer;
    list-style: none;

    &::-webkit-details-marker { display: none; }
    &:focus-visible { outline: 2px solid $color-comms-light; outline-offset: 5px; }
  }

  &__label { grid-column: 1; color: $color-gold-light; font-size: .64rem; letter-spacing: .14em; text-transform: uppercase; }
  &__title {
    @include type-section-title; grid-column: 1;   }
  &__description { grid-column: 1; max-width: 58ch; color: $color-text-muted; font-size: $text-sm; line-height: $leading-relaxed; }
  &__toggle { grid-column: 2; grid-row: 1 / span 3; align-self: center; justify-self: end; color: $color-comms-light; font-size: 1.5rem; transition: transform .25s $ease-out-expo; }

  &[open] .pricing-estimate__toggle { transform: rotate(45deg); }

  &__content { padding: 0 0 $space-6; animation: pricing-estimate-enter .3s $ease-out-expo both; }
}

@keyframes pricing-row-enter {
  from { opacity: 0; transform: translateY(9px); }
  to { opacity: 1; transform: none; }
}

@keyframes pricing-estimate-enter {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: none; }
}

@media (max-width: 560px) {
  .pricing-row {
    grid-template-columns: 1.5rem minmax(0, 1fr);
    align-items: start;
    gap: $space-2 $space-3;
    padding-inline: 0;

    &__amount { grid-column: 2; justify-items: start; display: flex; align-items: baseline; gap: $space-2; }
  }

  .pricing-note { margin-left: 0; }
  .pricing-actions { align-items: stretch; flex-direction: column; }
  .pricing-actions > * { justify-content: center; }
}

@media (prefers-reduced-motion: reduce) {
  .pricing-row, .pricing-estimate__content { animation: none; }
  .pricing-estimate__toggle { transition: none; }
}
</style>
