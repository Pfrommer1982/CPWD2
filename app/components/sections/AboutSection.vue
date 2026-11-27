<script setup lang="ts">
import { localeList, resolveLocaleMessage } from '~/utils/i18n'

const about = useSectionTranslations('about')
const localePath = useLocalePath()
const visualRef = ref<HTMLElement | null>(null)
const { playing, motionEnabled, paused } = useVisualPlayback(visualRef)
const steps = computed(() => localeList<Record<string, unknown>>(about.tm('process.steps')).map(step => ({
  title: resolveLocaleMessage(step.title, about.rt),
  body: resolveLocaleMessage(step.body, about.rt),
})))

</script>

<template>
  <section class="about-section section" :class="{ 'about-section--motion': motionEnabled }" :style="{ '--route-play-state': playing ? 'running' : 'paused' }" aria-labelledby="home-approach-heading">
    <div class="container">
      <header class="about-section__header">
        <div>
          <p class="section-label">{{ about.t('hook.label') }}</p>
          <h2 id="home-approach-heading" class="about-section__heading">{{ about.t('hook.heading') }}</h2>
        </div>
        <div class="about-section__intro">
          <p class="about-section__body">{{ about.t('hook.body') }}</p>
          <NuxtLink :to="localePath('/about')" class="about-section__link">{{ about.t('hook.cta') }} <span aria-hidden="true">↗</span></NuxtLink>
        </div>
      </header>

      <div class="release-route">
        <div class="release-route__register">
          <p>{{ about.t('process.label') }}</p>
          <span aria-hidden="true">CPWD / R—03</span>
          <button class="release-route__pause" type="button" :aria-pressed="paused" @click="paused = !paused">
            <span aria-hidden="true">{{ paused ? '▷' : 'Ⅱ' }}</span>
            {{ about.t(paused ? 'process.resume' : 'process.pause') }}
          </button>
        </div>
        <ol ref="visualRef" class="release-route__steps">
          <li v-for="(step, index) in steps" :key="index" class="release-route__phase" :style="{ '--phase': index }">
            <div class="release-route__number" aria-hidden="true"><span>0{{ index + 1 }}</span><span class="release-route__registration">┐</span></div>
            <div class="release-route__track" aria-hidden="true"><span /></div>
            <span class="release-route__node" aria-hidden="true"><i /></span>
            <div class="release-route__copy">
              <h3>{{ step.title }}</h3>
              <p>{{ step.body }}</p>
            </div>
          </li>
        </ol>
        <footer class="release-route__footer">
          <span class="release-route__note"><span aria-hidden="true">↳</span> {{ about.t('process.note') }}</span>
          <span class="release-route__destination"><span aria-hidden="true">◇</span> {{ about.t('process.destination') }}</span>
        </footer>
      </div>
    </div>
  </section>
</template>

<style lang="scss" scoped>
.about-section {
  position: relative;
  background: $color-bg-alt;
  border-block: 1px solid $color-border;
  overflow: hidden;
  &__header { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(32px, 6vw, 80px); align-items: start; }
  &__header .section-label { margin-bottom: $space-4; }
  &__heading { @include type-section-title; max-width: 19ch; text-wrap: balance; }
  &__body { @include type-lead-copy; max-width: 48ch; color: $color-text-muted; }
  &__link { display: inline-flex; align-items: center; gap: 32px; min-height: 44px; padding-block: 8px; margin-top: 16px; color: $color-gold-light; text-decoration: underline; text-underline-offset: 5px; }
}
.release-route {
  margin-top: clamp(48px, 6vw, 80px);
  position: relative;
  &__register { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px 16px; padding-block: 16px; border-top: 1px solid $color-border-hover; font-family: $font-mono; font-size: $text-xs; color: $color-text-muted; letter-spacing: .12em; }
  &__register > span { color: $color-gold-light; margin-left: auto; }
  &__pause { display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 8px; font: inherit; letter-spacing: .03em; color: $color-text; background: transparent; border: 0; cursor: pointer; &:hover { color: $color-gold-light; } &:focus-visible { outline: 1px solid $color-gold-light; outline-offset: 2px; } }
  &__pause > span { color: $color-gold-light; }
  &__steps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; list-style: none; padding: 20px 0 0; margin: 0; }
  &__phase { position: relative; min-width: 0; }
  &__number { display: flex; align-items: flex-start; justify-content: space-between; height: 112px; color: rgba($color-gold-light, .5); font-family: $font-display; font-weight: 300; font-size: clamp(64px, 6vw, 88px); line-height: 1; }
  &__registration { font-family: $font-mono; font-size: 22px; color: $color-text-muted; margin-top: 5px; }
  &__track { position: absolute; left: 10px; top: 110px; width: calc(100% + 32px); height: 1px; background: rgba($color-gold-light, .25); }
  &__track > span { display: block; width: 100%; height: 100%; background: $color-gold-light; transform-origin: left; box-shadow: 0 0 8px rgba($color-gold-light, .45); }
  &__node { position: absolute; left: 0; top: 100px; width: 21px; height: 21px; border: 1px solid rgba($color-gold-light, .7); background: $color-bg-alt; display: grid; place-items: center; }
  &__node > i { width: 7px; height: 7px; background: $color-gold-light; }
  &__phase:last-child &__track { width: calc(100% - 10px); background: repeating-linear-gradient(90deg, rgba($color-gold-light, .3) 0 3px, transparent 3px 9px); }
  &__phase:last-child &__track > span { background: repeating-linear-gradient(90deg, $color-gold-light 0 3px, transparent 3px 9px); }
  &__copy { margin-top: 36px; padding-right: 16px; }
  &__copy h3 { @include type-card-title; margin-bottom: 12px; }
  &__copy p { @include type-body-copy; max-width: 34ch; color: $color-text-muted; }
  &__footer { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 20px; margin-top: 40px; border-top: 1px solid $color-border-hover; padding-top: 20px; }
  &__note { font-size: $text-sm; color: $color-text-muted; }
  &__note > span { color: $color-gold-light; margin-right: 8px; }
  &__destination { display: inline-flex; align-items: center; gap: 14px; font-family: $font-mono; font-size: $text-sm; color: $color-text; letter-spacing: .08em; text-transform: uppercase; }
  &__destination > span { color: $color-gold-light; font-size: 24px; line-height: 1; }
}
.about-section--motion {
  .release-route__track > span { animation: route-relay-first 8.4s $ease-in-out infinite both; }
  .release-route__phase:nth-child(2) .release-route__track > span { animation-name: route-relay-second; }
  .release-route__phase:nth-child(3) .release-route__track > span { animation-name: route-relay-third; }
  .release-route__node { animation: route-latch-first 8.4s ease-out infinite both; }
  .release-route__phase:nth-child(2) .release-route__node { animation-name: route-latch-second; }
  .release-route__phase:nth-child(3) .release-route__node { animation-name: route-latch-third; }
  .release-route__registration { animation: route-registration 8.4s $ease-out-expo infinite both; }
  .release-route__phase:nth-child(2) .release-route__registration { animation-delay: 2.1s; }
  .release-route__phase:nth-child(3) .release-route__registration { animation-delay: 4.2s; }
  .release-route__destination > span { animation: route-destination 8.4s ease-in-out infinite both; }
  .release-route * { animation-play-state: var(--route-play-state, paused) !important; }
}
@keyframes route-relay-first {
  0%, 4% { scale: 0 1; }
  25%, 92% { scale: 1 1; }
  100% { scale: 0 1; }
}
@keyframes route-relay-second {
  0%, 28% { scale: 0 1; }
  50%, 92% { scale: 1 1; }
  100% { scale: 0 1; }
}
@keyframes route-relay-third {
  0%, 53% { scale: 0 1; }
  75%, 92% { scale: 1 1; }
  100% { scale: 0 1; }
}
@keyframes route-latch-first {
  0%, 4%, 100% { box-shadow: 0 0 0 0 transparent; border-color: rgba($color-gold-light, .35); }
  15%, 90% { box-shadow: 0 0 0 5px rgba($color-gold, .13), 0 0 20px rgba($color-gold-light, .35); border-color: $color-gold-light; }
}
@keyframes route-latch-second {
  0%, 28%, 100% { box-shadow: 0 0 0 0 transparent; border-color: rgba($color-gold-light, .35); }
  40%, 90% { box-shadow: 0 0 0 5px rgba($color-gold, .13), 0 0 20px rgba($color-gold-light, .35); border-color: $color-gold-light; }
}
@keyframes route-latch-third {
  0%, 53%, 100% { box-shadow: 0 0 0 0 transparent; border-color: rgba($color-gold-light, .35); }
  65%, 90% { box-shadow: 0 0 0 5px rgba($color-gold, .13), 0 0 20px rgba($color-gold-light, .35); border-color: $color-gold-light; }
}
@keyframes route-registration {
  0%, 4%, 100% { translate: -10px 10px; opacity: .35; }
  18%, 90% { translate: 0 0; opacity: 1; }
}
@keyframes route-destination {
  0%, 68%, 100% { scale: .8; opacity: .45; }
  78%, 90% { scale: 1.25; opacity: 1; }
}
@media (max-width: 800px) {
  .about-section { &__header { grid-template-columns: 1fr; gap: 24px; } &__heading { max-width: 22ch; } }
  .release-route {
    margin-top: 40px;
    &__register { letter-spacing: .05em; }
    &__register > span { display: none; }
    &__steps { display: block; padding-top: 24px; }
    &__phase { display: grid; grid-template-columns: 58px 1fr; gap: 24px; padding: 0 0 40px; }
    &__number { height: auto; font-size: 48px; line-height: 1; color: rgba($color-gold-light, .65); }
    &__registration { display: none; }
    &__node { left: 25px; top: 66px; width: 13px; height: 13px; }
    &__node > i { width: 5px; height: 5px; }
    &__track { left: 31px; top: 74px; width: 1px; height: calc(100% - 86px); }
    &__track > span { transform-origin: top; }
    &__phase:last-child { padding-bottom: 0; }
    &__phase:last-child &__track { display: none; }
    &__copy { margin-top: 0; padding: 0; }
    &__copy h3 { margin-bottom: 8px; }
    &__copy p { max-width: none; }
    &__footer { align-items: flex-start; flex-direction: column; gap: 16px; margin-top: 32px; }
  }
  .about-section--motion .release-route__track > span { animation-name: route-relay-first-vertical; }
  .about-section--motion .release-route__phase:nth-child(2) .release-route__track > span { animation-name: route-relay-second-vertical; }
}
@keyframes route-relay-first-vertical {
  0%, 4% { scale: 1 0; } 25%, 92% { scale: 1 1; } 100% { scale: 1 0; }
}
@keyframes route-relay-second-vertical {
  0%, 28% { scale: 1 0; } 50%, 92% { scale: 1 1; } 100% { scale: 1 0; }
}
@media (prefers-reduced-motion: reduce) { .release-route * { animation: none !important; } .release-route__pause { display: none; } }
</style>
