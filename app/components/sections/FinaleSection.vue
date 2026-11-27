<script setup lang="ts">
import { localeList, resolveLocaleMessage } from '~/utils/i18n'
import { CPWD_GITHUB_URL, CPWD_LINKEDIN_URL } from '~/constants/brand'
const finale = useSectionTranslations('common.finale')
const localePath = useLocalePath()
const year = new Date().getFullYear()
const rows = computed(() => localeList<Record<string, unknown>>(finale.tm('rows')).map(item => {
  const action = resolveLocaleMessage(item.action, finale.rt)
  const routes: Record<string, string> = { 'local-website': localePath('/website-laten-maken-berghem'), 'project-estimator': localePath('/project-estimator'), faq: localePath('/faq'), linkedin: CPWD_LINKEDIN_URL, github: CPWD_GITHUB_URL }
  return { text: resolveLocaleMessage(item.text, finale.rt), href: routes[action], external: action === 'linkedin' || action === 'github' }
}))
</script>

<template>
  <footer class="finale">
    <div class="container">
      <div class="finale__main">
        <div>
          <span class="section-label">{{ finale.t('label') }}</span>
          <h2 class="font-display">{{ finale.t('heading') }}</h2>
          <p class="finale__body">{{ finale.t('body') }}</p>
        </div>
        <div class="finale__actions">
          <NuxtLink :to="localePath('/contact')" class="btn-primary" @click="trackSiteAction('homepage_contact')">{{ finale.t('cta') }}</NuxtLink>
          <a href="mailto:info@cpwd.nl" @click="trackSiteAction('email_click')">info@cpwd.nl</a>
        </div>
      </div>
      <div class="finale__meta">
        <NuxtLink :to="localePath('/')" aria-label="CPWD"><UiAppLogo :height="32" /></NuxtLink>
        <nav class="finale__links">
          <a v-for="row in rows" :key="row.href" :href="row.href" :target="row.external ? '_blank' : undefined" :rel="row.external ? 'noopener noreferrer' : undefined">{{ row.text }}</a>
          <NuxtLink :to="localePath('/privacy')">{{ finale.t('privacyLink') }}</NuxtLink>
          <NuxtLink :to="localePath('/terms')">{{ finale.t('termsLink') }}</NuxtLink>
        </nav>
      </div>
      <div class="finale__bottom">
        <span>{{ finale.t('location') }}</span>
        <span>{{ finale.t('copy', { year }) }}</span>
      </div>
    </div>
  </footer>
</template>

<style lang="scss" scoped>
.finale {
  background: $color-bg;
  padding-block: clamp(64px, 10vw, 120px) $space-6;
  border-top: 1px solid $color-border;
  &__main { display: flex; justify-content: space-between; align-items: center; gap: $space-8; padding-bottom: $space-12; }
  h2 {
    @include type-section-title; max-width: 16ch; margin-block: $space-4;    }
  &__body {
    @include type-body-copy; max-width: 52ch; color: $color-text-muted;  }
  &__actions { flex-shrink: 0; display: flex; flex-direction: column; align-items: center; gap: $space-4; }
  &__actions > a:last-child { padding: $space-2; color: $color-text-muted; text-decoration: underline; text-underline-offset: 4px; }
  &__meta { display: flex; align-items: center; justify-content: space-between; gap: $space-6; border-block: 1px solid $color-border; padding-block: $space-5; }
  &__links { display: flex; flex-wrap: wrap; gap: $space-2 $space-5; font-size: $text-sm; color: $color-text-muted; a { display: inline-flex; align-items: center; min-height: 44px; &:hover { color: $color-gold-light; } } }
  &__bottom { display: flex; justify-content: space-between; gap: $space-4; padding-top: $space-5; color: $color-text-muted; font-size: $text-sm; }
  @media (max-width: 800px) { &__main, &__meta, &__bottom { flex-direction: column; align-items: flex-start; } &__actions { align-items: flex-start; } }
}
</style>
