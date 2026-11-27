<script setup lang="ts">
import { localeList, resolveLocaleMessage } from '~/utils/i18n'
const services = useSectionTranslations('services')
const localePath = useLocalePath()
const items = computed(() => localeList<Record<string, unknown>>(services.tm('items')).slice(0, 3).map(item => ({
  title: resolveLocaleMessage(item.title, services.rt), desc: resolveLocaleMessage(item.desc, services.rt),
})))
</script>

<template>
  <section class="services-intro section" aria-labelledby="services-intro-heading">
    <div class="container services-intro__layout">
      <header>
        <span class="section-label">{{ services.t('label') }}</span>
        <h2 id="services-intro-heading" class="font-display">{{ services.t('heading') }}</h2>
        <p>{{ services.t('intro') }}</p>
        <NuxtLink :to="localePath('/services')" class="services-intro__link">{{ services.t('teaser.cta') }}</NuxtLink>
      </header>
      <ul>
        <li v-for="item in items" :key="item.title">
          <h3 class="font-display">{{ item.title }}</h3>
          <p>{{ item.desc }}</p>
        </li>
      </ul>
    </div>
  </section>
</template>

<style lang="scss" scoped>
.services-intro {
  background: $color-bg-alt;
  &__layout { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(40px, 7vw, 100px); }
  h2 {
    @include type-section-title; max-width: 17ch; margin-block: $space-5;    }
  p {
    @include type-body-copy; max-width: 48ch; color: $color-text-muted;  }
  ul { list-style: none; padding: 0; }
  li { padding-block: $space-5; border-top: 1px solid $color-border; }
  h3 {
    @include type-card-title; margin-bottom: $space-2;   }
  &__link { display: inline-flex; margin-top: $space-4; padding-block: $space-3; text-decoration: underline; text-underline-offset: 5px; color: $color-gold-light; }
  @media (max-width: 800px) { &__layout { grid-template-columns: 1fr; } }
}
</style>
