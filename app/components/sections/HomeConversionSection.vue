<script setup lang="ts">
const copy = useSectionTranslations('homeConversion')
const localePath = useLocalePath()
const visualRef = ref<HTMLElement | null>(null)
const activeLayer = ref(0)
const manualSelection = ref(false)
const { playing, motionEnabled, paused, focused, hover, leave } = useVisualPlayback(visualRef)
let tourTimer: ReturnType<typeof setInterval> | null = null

function selectLayer(index: number) {
  activeLayer.value = index
  manualSelection.value = true
  paused.value = true
}
function togglePlayback() {
  if (paused.value) {
    manualSelection.value = false
    focused.value = false
    leave()
  }
  paused.value = !paused.value
}
function clearTour() {
  if (tourTimer) clearInterval(tourTimer)
  tourTimer = null
}
watch(playing, (isPlaying) => {
  clearTour()
  if (isPlaying) tourTimer = setInterval(() => { activeLayer.value = (activeLayer.value + 1) % 3 }, 6500)
})
onUnmounted(clearTour)

const levers = computed(() => [
  { key: 'offer', number: '01', title: copy.t('levers.offer.title'), body: copy.t('levers.offer.body') },
  { key: 'proof', number: '02', title: copy.t('levers.proof.title'), body: copy.t('levers.proof.body') },
  { key: 'next', number: '03', title: copy.t('levers.next.title'), body: copy.t('levers.next.body') },
])

</script>

<template>
  <section
    id="website-aanbod"
    class="home-conversion"
    aria-labelledby="home-conversion-heading"
  >
    <div class="container">
      <header class="home-conversion__head">
        <div>
          <p class="section-label">{{ copy.t('label') }}</p>
          <h2 id="home-conversion-heading" class="home-conversion__title">{{ copy.t('heading') }}</h2>
        </div>
        <p class="home-conversion__lead">{{ copy.t('intro') }}</p>
      </header>

      <div class="home-conversion__layout">
        <div class="home-conversion__brief" @focusin="focused = true" @focusout="focused = false">
          <p class="home-conversion__instruction"><span aria-hidden="true">↳</span> {{ copy.t('diagram.instruction') }}</p>
          <ol class="home-conversion__levers">
            <li v-for="(lever, index) in levers" :key="lever.key" class="home-conversion__lever" :class="{ 'is-active': activeLayer === index }">
              <h3>
                <button
                  type="button"
                  :aria-pressed="activeLayer === index"
                  aria-controls="website-composition"
                  @click="selectLayer(index)"
                >
                  <span class="home-conversion__number" aria-hidden="true">{{ lever.number }}</span>
                  <span>{{ lever.title }}</span>
                  <span class="home-conversion__select" aria-hidden="true">→</span>
                </button>
                <span class="home-conversion__mobile-heading">
                  <span class="home-conversion__number" aria-hidden="true">{{ lever.number }}</span>
                  <span>{{ lever.title }}</span>
                </span>
              </h3>
              <p>{{ lever.body }}</p>
            </li>
          </ol>
        </div>

        <figure
          id="website-composition"
          ref="visualRef"
          class="composition"
          :aria-label="copy.t('diagram.label')"
          :class="{ 'composition--animated': motionEnabled, 'composition--manual': manualSelection }"
          :data-layer="activeLayer"
          :style="{ '--diagram-play-state': playing ? 'running' : 'paused' }"
        >
          <figcaption class="composition__caption">
            <span>CPWD / WEB</span>
            <span aria-hidden="true">CPWD / 0{{ activeLayer + 1 }}</span>
          </figcaption>
          <div class="composition__controls" @pointerenter="hover" @pointerleave="leave" @focusin="focused = true" @focusout="focused = false" role="group" :aria-label="copy.t('diagram.instruction')">
            <button
              v-for="(lever, index) in levers"
              :key="lever.key"
              type="button"
              :aria-pressed="activeLayer === index"
              aria-controls="website-composition-drawing"
              @click="selectLayer(index)"
            >
              <span aria-hidden="true">{{ lever.number }}</span>
              {{ copy.t(`diagram.controls.${lever.key}`) }}
            </button>
          </div>
          <div id="website-composition-drawing" class="composition__drawing" aria-hidden="true" @pointerenter="hover" @pointerleave="leave">
            <span class="composition__axis composition__axis--x">X — 001 / 024</span>
            <span class="composition__axis composition__axis--y">Y — 001 / 016</span>
            <span class="composition__cross composition__cross--tl">+</span>
            <span class="composition__cross composition__cross--tr">+</span>
            <span class="composition__cross composition__cross--bl">+</span>
            <span class="composition__cross composition__cross--br">+</span>
            <div class="composition__measure"><span />{{ copy.t('diagram.structure') }}<span /></div>
            <div class="composition__desktop">
              <div class="composition__chrome"><span /><span /><span /><i>CPWD / WEB</i></div>
              <div class="composition__nav"><b>CPWD</b><span /><span /><span /></div>
              <div class="composition__feature">
                <div class="composition__copy">
                  <span class="composition__eyebrow" />
                  <strong>{{ copy.t('diagram.website') }}</strong>
                  <span class="composition__text-line" /><span class="composition__text-line composition__text-line--short" />
                  <span class="composition__cta">{{ copy.t('diagram.contact') }} <i>↗</i></span>
                </div>
                <div class="composition__image"><span /><span /><span /><span /></div>
              </div>
              <div class="composition__modules"><span /><span /><span /></div>
              <div class="composition__baseline"><span />CPWD<span /></div>
            </div>
            <div class="composition__mobile">
              <span class="composition__mobile-speaker" />
              <b>CPWD</b><span class="composition__mobile-title" /><span class="composition__mobile-title" />
              <span class="composition__mobile-image" /><span class="composition__mobile-line" /><span class="composition__mobile-line" />
              <span class="composition__mobile-cta" />
            </div>
            <div class="composition__scope">
              <span>{{ copy.t('diagram.content') }}<b>✓</b></span>
              <span>{{ copy.t('diagram.features') }}<b>✓</b></span>
              <span>{{ copy.t('diagram.price') }}<b>✓</b></span>
            </div>
            <span class="composition__dimension">{{ copy.t('diagram.responsive') }} <i>↔</i></span>
          </div>
          <div class="composition__legend">
            <span class="composition__index">0{{ activeLayer + 1 }} / 03</span>
            <span>{{ copy.t(`diagram.layers.${levers[activeLayer]!.key}`) }}</span>
            <span class="composition__marker" aria-hidden="true">⌖</span>
          </div>
          <div class="composition__playback">
            <button
              type="button"
              :aria-pressed="paused"
              @click="togglePlayback"
            >
              <span aria-hidden="true">{{ paused ? '▷' : 'Ⅱ' }}</span>
              {{ copy.t(paused ? 'diagram.resume' : 'diagram.pause') }}
            </button>
          </div>
        </figure>
      </div>

      <footer class="home-conversion__footer">
        <NuxtLink :to="localePath('/contact')" class="link-arrow" data-cursor="view" @click="trackSiteAction('homepage_contact')">
          {{ copy.t('contactCta') }} <span aria-hidden="true">↗</span>
        </NuxtLink>
        <NuxtLink :to="localePath('/project-estimator')" class="home-conversion__guide" data-cursor="hover">{{ copy.t('guideCta') }}</NuxtLink>
      </footer>
    </div>
  </section>
</template>

<style lang="scss" scoped>
.home-conversion {
  position: relative;
  padding-block: clamp(80px, 11vw, 144px);
  border-top: 1px solid $color-border;
  background: $color-bg;

  &__head { display: grid; grid-template-columns: 1.05fr 1fr; gap: clamp(32px, 6vw, 80px); align-items: end; margin-bottom: $space-10; }
  &__head .section-label { margin-bottom: $space-4; }
  &__title { @include type-section-title; max-width: 20ch; text-wrap: balance; }
  &__lead { @include type-lead-copy; color: $color-text-muted; max-width: 48ch; }
  &__layout { display: grid; grid-template-columns: .86fr 1.14fr; gap: clamp(32px, 5vw, 64px); align-items: center; }
  &__brief { min-width: 0; }
  &__instruction { font-family: $font-mono; font-size: $text-xs; color: $color-text-muted; margin-bottom: $space-4; letter-spacing: .04em; }
  &__instruction > span { color: $color-gold-light; margin-right: 8px; }
  &__levers { list-style: none; margin: 0; padding: 0; }
  &__lever { position: relative; padding: $space-4 0 $space-5; border-top: 1px solid $color-border-hover; }
  &__lever h3 { @include type-card-title; }
  &__lever button {
    width: 100%; display: grid; grid-template-columns: 28px 1fr 18px; align-items: start; gap: 14px;
    min-height: 44px; padding: 4px 0; text-align: left; color: $color-text;
    background: transparent; border: 0; cursor: pointer; font: inherit;
    &:hover { color: $color-gold-light; }
    &:focus-visible { outline: 1px solid $color-gold-light; outline-offset: 7px; }
  }
  &__mobile-heading { display: none; }
  &__number { font-family: $font-mono; font-size: $text-sm; color: $color-text-muted; padding-top: 4px; }
  &__select { font-family: $font-mono; font-size: 20px; color: $color-text-muted; }
  &__lever p { @include type-body-copy; color: $color-text-muted; margin: 4px 24px 0 42px; }
  &__lever::before { content: ''; position: absolute; top: -1px; left: 0; width: 28px; height: 2px; background: $color-gold-light; transform: scaleX(0); transform-origin: left; transition: transform .3s ease; }
  &__lever.is-active::before { transform: scaleX(1); }
  &__lever.is-active &__number, &__lever.is-active &__select { color: $color-gold-light; }
  &__footer { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: $space-5; border-top: 1px solid $color-border-hover; padding-top: $space-5; margin-top: $space-8; }
  &__guide { display: inline-flex; align-items: center; min-height: 44px; font-family: $font-mono; font-size: $text-xs; letter-spacing: $tracking-wide; text-transform: uppercase; color: $color-text-muted; &:hover { color: $color-gold-light; } }
}
.composition {
  --line: #{rgba($color-gold-light, .24)};
  margin: 0;
  min-width: 0;
  border: 1px solid var(--line);
  position: relative;
  background: $color-bg-alt;
  clip-path: polygon(0 0, calc(100% - 16px) 0, 100% 16px, 100% 100%, 16px 100%, 0 calc(100% - 16px));
  &__caption, &__legend { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 16px 20px; color: $color-text-muted; font-family: $font-mono; font-size: $text-xs; letter-spacing: .08em; text-transform: uppercase; }
  &__caption { border-bottom: 1px solid var(--line); }
  &__caption > span:last-child { color: $color-gold-light; white-space: nowrap; }
  &__controls { display: none; }
  &__controls button {
    display: flex; align-items: center; justify-content: center; flex-wrap: wrap; gap: 6px;
    min-height: 48px; padding: 8px 5px; background: transparent;
    border: 0; border-right: 1px solid var(--line); color: $color-text-muted;
    font: normal $text-xs $font-mono; cursor: pointer;
    &[aria-pressed='true'] { color: $color-text; background: rgba($color-gold, .16); box-shadow: inset 0 -2px $color-gold-light; }
    &:last-child { border-right: 0; }
    &:hover { color: $color-gold-light; }
    &:focus-visible { outline: 1px solid $color-gold-light; outline-offset: -4px; }
    > span { color: $color-gold-light; font-size: 10px; }
  }
  &__drawing { position: relative; aspect-ratio: 1.12; overflow: hidden; background-image: linear-gradient(rgba($color-gold, .045) 1px, transparent 1px), linear-gradient(90deg, rgba($color-gold, .045) 1px, transparent 1px); background-size: 24px 24px; }
  &__axis { position: absolute; font-family: $font-mono; font-size: 10px; color: $color-text-muted; letter-spacing: .12em; }
  &__axis--x { left: 30px; top: 12px; }
  &__axis--y { right: 12px; top: 38px; writing-mode: vertical-rl; }
  &__cross { position: absolute; font-family: $font-mono; color: $color-gold-light; font-size: 20px; line-height: 1; }
  &__cross--tl { left: 14px; top: 28px; } &__cross--tr { right: 14px; top: 28px; }
  &__cross--bl { left: 14px; bottom: 14px; } &__cross--br { right: 14px; bottom: 14px; }
  &__measure { position: absolute; top: 14%; left: 11%; width: 69%; display: flex; align-items: center; gap: 10px; font-family: $font-mono; font-size: 10px; color: $color-text-muted; letter-spacing: .1em; text-transform: uppercase; }
  &__measure span { flex: 1; height: 1px; background: var(--line); }
  &__desktop { position: absolute; top: 23%; left: 11%; width: 72%; height: 59%; border: 1px solid rgba($color-gold-light, .58); background: #080f0b; box-shadow: 14px 16px 0 rgba($color-gold, .035); transform: translate(0, 0); transition: transform .65s $ease-out-expo, border-color .4s; }
  &__chrome { height: 9%; min-height: 16px; display: flex; gap: 4px; align-items: center; padding-inline: 8px; border-bottom: 1px solid var(--line); }
  &__chrome > span { width: 3px; height: 3px; background: $color-text-muted; }
  &__chrome i { margin-left: auto; font: normal 7px $font-mono; letter-spacing: .12em; color: $color-text-muted; }
  &__nav { display: flex; gap: 8px; align-items: center; padding: 4% 6%; }
  &__nav b { margin-right: auto; font: normal 10px $font-mono; letter-spacing: .12em; color: $color-gold-light; }
  &__nav > span { width: 9%; height: 2px; background: rgba($color-text, .3); }
  &__feature { display: grid; grid-template-columns: 1.25fr 1fr; gap: 8%; height: 48%; margin: 0 6%; border: 1px solid transparent; transition: border-color .5s; }
  &__copy { display: flex; flex-direction: column; align-items: flex-start; justify-content: center; min-width: 0; }
  &__eyebrow { width: 25%; height: 2px; background: $color-gold-light; margin-bottom: 7px; }
  &__copy strong { font-family: $font-display; font-weight: 400; color: $color-text; font-size: clamp(14px, 2vw, 28px); line-height: 1.05; margin-bottom: 10px; }
  &__text-line { width: 96%; height: 2px; background: rgba($color-text, .28); margin-bottom: 4px; }
  &__text-line--short { width: 70%; }
  &__cta { display: flex; align-items: center; gap: 12px; margin-top: 9px; background: rgba($color-gold, .25); padding: 5px 8px; font: normal clamp(6px, .7vw, 9px) $font-mono; color: $color-text; text-transform: uppercase; }
  &__cta i { font-style: normal; }
  &__image { position: relative; border: 1px solid var(--line); background: repeating-linear-gradient(-45deg, transparent, transparent 6px, rgba($color-gold, .04) 6px, rgba($color-gold, .04) 7px); transition: transform .7s $ease-out-expo, background-color .4s; }
  &__image > span { position: absolute; width: 10px; height: 10px; border-color: $color-gold-light; border-style: solid; border-width: 0; }
  &__image > span:nth-child(1) { top: 8px; left: 8px; border-top-width: 1px; border-left-width: 1px; }
  &__image > span:nth-child(2) { top: 8px; right: 8px; border-top-width: 1px; border-right-width: 1px; }
  &__image > span:nth-child(3) { bottom: 8px; left: 8px; border-bottom-width: 1px; border-left-width: 1px; }
  &__image > span:nth-child(4) { bottom: 8px; right: 8px; border-bottom-width: 1px; border-right-width: 1px; }
  &__modules { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6%; margin: 5% 6% 0; height: 11%; }
  &__modules > span { background: rgba($color-gold, .07); border: 1px solid var(--line); transition: transform .65s $ease-out-expo, background-color .4s; }
  &__baseline { display: flex; align-items: center; gap: 8px; margin: 6% 6% 0; font: 6px $font-mono; color: $color-text-muted; }
  &__baseline span { flex: 1; height: 1px; background: var(--line); }
  &__mobile { position: absolute; top: 38%; left: 73%; width: 19%; height: 49%; padding: 6% 3% 3%; border: 1px solid $color-gold-light; background: #080f0b; transform: translate(0, 0); transition: transform .65s $ease-out-expo, box-shadow .5s; }
  &__mobile-speaker { position: absolute; top: 6px; left: 38%; width: 24%; height: 2px; background: rgba($color-text, .35); }
  &__mobile b { display: block; font: normal 7px $font-mono; color: $color-gold-light; margin-bottom: 12%; }
  &__mobile-title { display: block; width: 90%; height: 4%; background: rgba($color-text, .55); margin-bottom: 5%; }
  &__mobile-title:nth-of-type(3) { width: 66%; }
  &__mobile-image { display: block; width: 100%; height: 35%; border: 1px solid var(--line); background: repeating-linear-gradient(-45deg, transparent, transparent 5px, rgba($color-gold, .1) 5px, rgba($color-gold, .1) 6px); margin-block: 12%; }
  &__mobile-line { display: block; width: 90%; height: 2px; background: rgba($color-text, .3); margin-bottom: 7%; }
  &__mobile-cta { display: block; width: 60%; height: 8%; margin-top: 12%; background: rgba($color-gold, .5); }
  &__scope { position: absolute; top: 19%; right: 8%; width: 36%; padding: 8px 12px; border-left: 2px solid $color-gold-light; background: #0a120d; transform: translate(12px, -5px); opacity: 0; visibility: hidden; transition: transform .5s $ease-out-expo, opacity .3s, visibility .3s; }
  &__scope > span { display: flex; justify-content: space-between; gap: 12px; padding: 5px 0; font: normal 10px $font-mono; color: $color-text; text-transform: uppercase; letter-spacing: .08em; }
  &__scope b { color: $color-gold-light; font-weight: 400; }
  &__dimension { position: absolute; bottom: 5%; left: 12%; font: normal 10px $font-mono; letter-spacing: .1em; text-transform: uppercase; color: $color-text-muted; }
  &__dimension i { font-size: 16px; font-style: normal; color: $color-gold-light; margin-left: 8px; }
  &__legend { justify-content: flex-start; border-top: 1px solid var(--line); min-height: 58px; letter-spacing: .02em; text-transform: none; }
  &__index { color: $color-gold-light; white-space: nowrap; padding-right: 12px; border-right: 1px solid var(--line); }
  &__marker { margin-left: auto; color: $color-gold-light; font-size: 24px; }
  &[data-layer='0'] &__feature { border-color: rgba($color-gold-light, .45); }
  &[data-layer='0'] &__modules > span { background: rgba($color-gold, .18); }
  &[data-layer='1'] &__desktop { transform: translate(-16px, -12px) scale(.94); border-color: rgba($color-text, .4); }
  &[data-layer='1'] &__mobile { transform: translate(-12px, -26px) scale(1.12); box-shadow: 0 0 0 5px rgba($color-gold, .08); }
  &[data-layer='1'] &__image { transform: translate(8px, -6px); background-color: rgba($color-gold, .1); }
  &[data-layer='2'] &__scope { opacity: 1; visibility: visible; transform: translate(0, 10px); }
  &[data-layer='2'] &__desktop { transform: translate(-12px, 16px) scale(.94); }
  &[data-layer='2'] &__mobile { transform: translate(0, 14px); }
}
.composition {
  &__playback { display: flex; justify-content: flex-end; align-items: center; gap: 12px; border-top: 1px solid var(--line); padding: 4px 12px 4px 20px; font: normal $text-xs $font-mono; color: $color-text-muted; }
  &__playback button { display: inline-flex; gap: 8px; align-items: center; min-height: 44px; padding: 8px; background: transparent; border: 0; color: $color-text; font: inherit; cursor: pointer; &:hover { color: $color-gold-light; } &:focus-visible { outline: 1px solid $color-gold-light; outline-offset: -1px; } }
  &__playback button > span { color: $color-gold-light; }
  &--animated &__desktop { --register-x: -22px; --register-y: 12px; animation: composition-register 13s $ease-out-expo infinite both; }
  &--animated &__nav { --register-x: 0px; --register-y: -16px; animation: composition-assemble 6.5s $ease-out-expo infinite both; }
  &--animated &__copy { --register-x: -18px; --register-y: 0px; animation: composition-assemble 6.5s .18s $ease-out-expo infinite both; }
  &--animated &__image { --register-x: 22px; --register-y: -12px; animation: composition-assemble 6.5s .35s $ease-out-expo infinite both; }
  &--animated &__modules > span { --register-x: 0px; --register-y: 22px; animation: composition-assemble 6.5s .5s $ease-out-expo infinite both; }
  &--animated &__modules > span:nth-child(2) { animation-delay: .65s; }
  &--animated &__modules > span:nth-child(3) { animation-delay: .8s; }
  &--animated &__mobile { --register-x: 24px; --register-y: 28px; animation: composition-register 13s .45s $ease-out-expo infinite both; }
  &--animated &__measure > span { animation: composition-measure 6.5s $ease-in-out infinite both; }
  &--animated * { animation-play-state: var(--diagram-play-state, paused) !important; }
  &--manual * { animation: none !important; }
}
@keyframes composition-register {
  0%, 8% { translate: var(--register-x) var(--register-y); }
  20%, 88% { translate: 0 0; }
  100% { translate: var(--register-x) var(--register-y); }
}
@keyframes composition-assemble {
  0%, 9% { translate: var(--register-x) var(--register-y); opacity: .48; }
  28%, 78% { translate: 0 0; opacity: 1; }
  100% { translate: var(--register-x) var(--register-y); opacity: .48; }
}
@keyframes composition-measure {
  0%, 8% { transform: scaleX(.2); opacity: .4; }
  30%, 75% { transform: scaleX(1); opacity: 1; }
  100% { transform: scaleX(.2); opacity: .4; }
}
@media (max-width: 800px) {
  .home-conversion {
    &__head { grid-template-columns: 1fr; gap: $space-5; margin-bottom: $space-6; }
    &__title { max-width: 22ch; }
    &__layout { grid-template-columns: 1fr; gap: $space-6; }
    &__brief { order: 2; }
    &__instruction, &__lever button { display: none; }
    &__mobile-heading { display: grid; grid-template-columns: 28px 1fr; gap: 14px; padding-block: 4px; }
    &__lever::before { display: none; }
    &__lead { max-width: 56ch; }
    &__lever p { margin-left: 42px; }
    &__footer { align-items: flex-start; flex-direction: column; gap: 8px; }
  }
  .composition { max-width: 560px; width: 100%; margin-inline: auto; }
  .composition__controls { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-bottom: 1px solid var(--line); }
  .composition__copy strong { font-size: clamp(16px, 5vw, 28px); }
  .composition__cta { font-size: 7px; }
}
@media (max-width: 420px) {
  .composition__caption, .composition__legend { padding: 12px; font-size: 10px; }
  .composition__axis, .composition__measure, .composition__dimension { font-size: 8px; }
  .composition__drawing { aspect-ratio: 1; }
  .composition__scope { padding: 6px 8px; width: 42%; right: 7%; }
  .composition__scope > span { font-size: 8px; }
  .composition__chrome i { font-size: 6px; }
  .composition__copy strong { font-size: 16px; }
}
@media (prefers-reduced-motion: reduce) {
  .composition *, .home-conversion__lever::before { animation: none !important; transition: none !important; }
  .composition__playback { display: none; }
}
</style>
