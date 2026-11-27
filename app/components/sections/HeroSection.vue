<script setup lang="ts">
import { PROJECT_PRICING } from '~/data/projectPricing'

const hero = useSectionTranslations('hero')
const localePath = useLocalePath()
const { locale } = useI18n()
const sectionRef = ref<HTMLElement | null>(null)
const globeScrollProgress = ref(0)
useHeroGlobeScroll(globeScrollProgress, sectionRef)
const businessPrice = computed(() => new Intl.NumberFormat(locale.value === 'en' ? 'en-GB' : 'nl-NL', {
  style: 'currency', currency: PROJECT_PRICING.currency, maximumFractionDigits: 0,
}).format(PROJECT_PRICING.types.business.base))
</script>

<template>
  <section ref="sectionRef" class="hero section--hero" data-page-hero>
    <HeroGlobe :scroll-progress="globeScrollProgress" />
    <div class="container hero__shell">
      <div class="hero__content">
        <p class="hero__label section-label">{{ hero.t('descriptor') }}</p>
        <h1 class="hero__headline font-display">
          {{ hero.t('line1') }}<br>
          <span class="text-gold">{{ hero.t('line2') }}</span><br>
          {{ hero.t('line3') }}
        </h1>
        <p class="hero__promise">{{ hero.t('promise') }}</p>
        <div class="hero__actions">
          <NuxtLink :to="localePath('/contact')" class="btn-primary" @click="trackSiteAction('hero_contact')">
            {{ hero.t('problemCta') }}
          </NuxtLink>
          <NuxtLink :to="localePath('/work')" class="hero__work-link" @click="trackSiteAction('hero_view_work')">
            {{ hero.t('cta') }}
          </NuxtLink>
        </div>
        <p class="hero__price">{{ hero.t('priceNote', { price: businessPrice }) }}</p>
      </div>
    </div>
    <a href="#recent-work" class="hero__scroll">
      <span class="hero__scroll-line" aria-hidden="true" />
      <span>{{ hero.t('scroll') }}</span>
    </a>
  </section>
</template>

<style lang="scss" scoped>
.hero {
  position: relative;
  min-height: 100svh;
  display: flex;
  align-items: center;
  overflow: hidden;
  background: $color-bg;

  &__shell { position: relative; z-index: $z-raised; }
  &__content { max-width: 45rem; padding-block: clamp(112px, 14svh, 160px) 100px; }
  &__label { max-width: 38ch; margin-bottom: $space-5; color: $color-gold-light; }
  &__headline {
    @include type-page-title;
    font-size: clamp(2.7rem, min(7vw + 1rem, 10svh), 7rem);
    margin-bottom: $space-5;
  }
  &__promise { @include type-lead-copy; max-width: 48ch; color: $color-text-muted; }
  &__actions { display: flex; align-items: center; gap: $space-6; flex-wrap: wrap; margin-top: $space-5; }
  &__work-link {
    display: inline-flex; align-items: center; min-height: 44px; color: $color-text;
    text-decoration: underline; text-underline-offset: 5px;
    &:hover { color: $color-gold-light; }
  }
  &__price { max-width: 48ch; margin-top: $space-4; color: $color-text-muted; font-size: $text-sm; line-height: 1.5; }
  &__headline, &__promise, &__price, &__label { text-shadow: 0 2px 20px rgba(0, 0, 0, .9); }
  &__scroll {
    position: absolute; bottom: 20px; left: 50%; transform: translateX(-50%);
    z-index: $z-raised; display: flex; flex-direction: column; align-items: center;
    justify-content: flex-end; gap: 8px; min-width: 100px; min-height: 60px;
    color: $color-text-muted; font-family: $font-mono; font-size: $text-xs;
    letter-spacing: $tracking-wider; text-transform: uppercase;
    &:hover { color: $color-gold-light; }
    &:focus-visible { outline: 1px solid $color-gold-light; outline-offset: 5px; }
  }
  &__scroll-line {
    display: block; width: 1px; height: 28px;
    background: linear-gradient(to bottom, $color-gold-light, transparent);
    animation: scroll-bounce 2s ease-in-out infinite;
  }
  @media (max-width: 600px) {
    &__content { padding-top: 120px; padding-bottom: 112px; }
    &__headline { font-size: clamp(2.7rem, 9.4vw, 4.5rem); }
    &__actions { gap: $space-3 $space-5; }
    &__label { font-size: .8rem; line-height: 1.5; }
  }
  @media (prefers-reduced-motion: reduce) { &__scroll-line { animation: none; } }
}
</style>
