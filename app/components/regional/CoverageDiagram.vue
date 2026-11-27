<script setup lang="ts">
import { WORK_AREA_RADIUS_KM } from '~/data/workArea'

const copy = useSectionTranslations('localWebsite')
const diagramRef = ref<HTMLElement | null>(null)
const mounted = ref(false)
const inView = ref(false)
const entered = ref(false)
const visibleDocument = ref(true)
const paused = ref(false)
const { animateMotion } = useGraphicsCapability()
const playing = computed(() => mounted.value && inView.value && visibleDocument.value && animateMotion.value && !paused.value)
let observer: IntersectionObserver | null = null
const branches = [
  { name: 'Oss', path: 'M215 205H150V90H85', x: 72, y: 90, textX: 52, textY: 60 },
  { name: 'Uden', path: 'M305 215H380V110H435', x: 448, y: 110, textX: 410, textY: 80 },
  { name: 'Nijmegen', path: 'M305 250H365V355H425', x: 438, y: 355, textX: 372, textY: 402 },
  { name: "'s-Hertogenbosch", path: 'M215 250H155V350H105', x: 92, y: 350, textX: 30, textY: 402 },
]

function syncDocumentVisibility() { visibleDocument.value = !document.hidden }

onMounted(() => {
  mounted.value = true
  syncDocumentVisibility()
  document.addEventListener('visibilitychange', syncDocumentVisibility)
  observer = new IntersectionObserver(([entry]) => {
    inView.value = entry?.isIntersecting ?? false
    if (inView.value) entered.value = true
  }, { threshold: 0.2 })
  if (diagramRef.value) observer.observe(diagramRef.value)
})
onBeforeUnmount(() => {
  observer?.disconnect()
  document.removeEventListener('visibilitychange', syncDocumentVisibility)
})
</script>

<template>
  <figure
    ref="diagramRef"
    class="coverage-diagram"
    :aria-label="copy.t('diagram.label')"
    :class="{ 'coverage-diagram--entered': entered && animateMotion, 'coverage-diagram--playing': playing }"
  >
    <figcaption class="coverage-diagram__caption">
      <span>CPWD / BERGHEM</span>
      <span aria-hidden="true">CPWD / R—25</span>
    </figcaption>
    <div class="coverage-diagram__drawing" aria-hidden="true">
      <span class="coverage-diagram__registration coverage-diagram__registration--top">+</span>
      <span class="coverage-diagram__registration coverage-diagram__registration--bottom">+</span>
      <svg viewBox="0 0 520 440" fill="none">
        <path class="coverage-diagram__construction" d="M260 20V420M20 230H500M30 30H490V410H30Z" />
        <path class="coverage-diagram__boundary" d="M175 48H330L470 180V286L352 388H170L48 282V164Z" />
        <g v-for="(branch, index) in branches" :key="branch.name" :style="{ '--branch': index }">
          <path class="coverage-diagram__route-base" :d="branch.path" />
          <path class="coverage-diagram__route-trace" :d="branch.path" pathLength="1" />
          <path class="coverage-diagram__route-relay" :d="branch.path" />
          <rect class="coverage-diagram__station" :x="branch.x - 7" :y="branch.y - 7" width="14" height="14" />
          <rect class="coverage-diagram__station-core" :x="branch.x - 2" :y="branch.y - 2" width="4" height="4" />
          <text class="coverage-diagram__town" :x="branch.textX" :y="branch.textY">{{ branch.name }}</text>
        </g>
        <rect class="coverage-diagram__hub-shadow" x="217" y="198" width="110" height="78" />
        <path class="coverage-diagram__hub" d="M205 189H302L315 202V270H218L205 257Z" />
        <text class="coverage-diagram__hub-code" x="225" y="215">CPWD</text>
        <text class="coverage-diagram__hub-name" x="225" y="246">Berghem</text>
        <path class="coverage-diagram__bracket" d="M193 205V177H223M297 282H327V254" />
      </svg>
      <span class="coverage-diagram__scale">{{ copy.t('diagram.radius', { radius: WORK_AREA_RADIUS_KM }) }}</span>
    </div>
    <footer class="coverage-diagram__footer">
      <button
        type="button"
        :aria-pressed="paused"
        :disabled="!mounted || !animateMotion"
        @click="paused = !paused"
      >
        <span aria-hidden="true">{{ paused ? '▷' : 'Ⅱ' }}</span>
        {{ copy.t(paused ? 'diagram.resume' : 'diagram.pause') }}
      </button>
    </footer>
  </figure>
</template>

<style lang="scss" scoped>
.coverage-diagram {
  position: relative;
  margin: 0;
  min-width: 0;
  border: 1px solid rgba($color-gold-light, .3);
  background: $color-bg-alt;
  &__caption, &__footer { display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 15px 18px; font: normal $text-xs $font-mono; color: $color-text-muted; }
  &__caption { border-bottom: 1px solid $color-border-hover; letter-spacing: .08em; text-transform: uppercase; }
  &__caption > span:last-child { color: $color-gold-light; white-space: nowrap; }
  &__drawing { position: relative; background-image: linear-gradient(rgba($color-gold, .045) 1px, transparent 1px), linear-gradient(90deg, rgba($color-gold, .045) 1px, transparent 1px); background-size: 26px 26px; }
  svg { display: block; width: 100%; height: auto; }
  &__registration { position: absolute; color: $color-gold-light; font: 20px $font-mono; }
  &__registration--top { top: 14px; left: 14px; }
  &__registration--bottom { right: 14px; bottom: 14px; }
  &__construction { stroke: rgba($color-gold-light, .12); stroke-width: 1; stroke-dasharray: 2 7; }
  &__boundary { stroke: rgba($color-gold-light, .14); stroke-width: 1; }
  &__route-base { stroke: rgba($color-gold-light, .22); stroke-width: 1; }
  &__route-trace { stroke: rgba($color-gold-light, .65); stroke-width: 1.2; }
  &__route-relay { stroke: $color-gold-light; stroke-width: 3; stroke-dasharray: 14 130; opacity: 0; }
  &__station { fill: $color-bg-alt; stroke: $color-gold-light; stroke-width: 1; }
  &__station-core { fill: $color-gold-light; }
  &__town { fill: $color-text; font: 17px $font-mono; }
  &__hub-shadow { fill: rgba($color-gold, .05); stroke: rgba($color-gold-light, .15); }
  &__hub { fill: #09110d; stroke: $color-gold-light; }
  &__hub-code { fill: $color-gold-light; font: 12px $font-mono; letter-spacing: 3px; }
  &__hub-name { fill: $color-text; font: 28px $font-display; }
  &__bracket { stroke: rgba($color-gold-light, .5); }
  &__scale { position: absolute; left: 18px; bottom: 13px; font: $text-xs $font-mono; color: $color-text-muted; letter-spacing: .05em; text-transform: uppercase; }
  &__footer { justify-content: flex-end; border-top: 1px solid $color-border-hover; padding-block: 6px; }
  button { display: inline-flex; align-items: center; justify-content: center; gap: 9px; min-height: 44px; padding: 7px 0 7px 10px; border: 0; background: none; color: $color-text; font: inherit; white-space: nowrap; cursor: pointer; }
  button > span { color: $color-gold-light; }
  button:hover { color: $color-gold-light; }
  button:focus-visible { outline: 1px solid $color-gold-light; outline-offset: 3px; }
  button:disabled { color: $color-text-muted; cursor: default; }
  &--entered &__route-trace { animation: region-route-register 1.6s ease-out both; animation-delay: calc(var(--branch) * .3s); animation-play-state: paused; }
  &--entered &__route-relay { animation: region-relay 8s linear infinite; animation-delay: calc(var(--branch) * -.8s); animation-play-state: paused; }
  &--entered &__station-core { animation: region-station 8s ease-in-out infinite; animation-delay: calc(var(--branch) * -.8s); animation-play-state: paused; }
  &--playing &__route-trace, &--playing &__route-relay, &--playing &__station-core { animation-play-state: running; }
}
@keyframes region-route-register { from { stroke-dasharray: 1; stroke-dashoffset: 1; } to { stroke-dasharray: 1; stroke-dashoffset: 0; } }
@keyframes region-relay { 0%, 7% { opacity: 0; stroke-dashoffset: 200; } 12%, 42% { opacity: .9; } 55%, 100% { opacity: 0; stroke-dashoffset: -120; } }
@keyframes region-station { 0%, 36%, 67%, 100% { opacity: .4; } 42%, 55% { opacity: 1; } }
@media(max-width: 480px) {
  .coverage-diagram {
    &__caption, &__footer { padding-inline: 12px; font-size: 10px; gap: 10px; }
    &__caption { letter-spacing: .03em; }
    &__scale { left: 12px; font-size: 10px; }
  }
}
@media(prefers-reduced-motion: reduce) {
  .coverage-diagram { &__route-trace, &__route-relay, &__station-core { animation: none !important; } &__route-relay { display: none; } }
}
</style>
