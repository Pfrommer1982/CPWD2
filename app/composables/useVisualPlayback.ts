import type { Ref } from 'vue'

/** Playback for a decorative visual, independent of the height of its text section. */
export function useVisualPlayback(target: Ref<HTMLElement | null>) {
  const { animateMotion } = useGraphicsCapability()
  const hasStarted = ref(false)
  const inView = ref(false)
  const documentVisible = ref(true)
  const paused = ref(false)
  const hovered = ref(false)
  const focused = ref(false)
  const mounted = ref(false)
  let observer: IntersectionObserver | null = null

  const playing = computed(() => mounted.value && animateMotion.value && inView.value
    && documentVisible.value && !paused.value && !hovered.value && !focused.value)
  const motionEnabled = computed(() => mounted.value && hasStarted.value && animateMotion.value)

  function updateVisibility() {
    documentVisible.value = document.visibilityState === 'visible'
  }
  function hover(event: PointerEvent) {
    // Touch pointers must not leave a permanent synthetic hover after a tap.
    if (event.pointerType === 'mouse') hovered.value = true
  }
  function leave() { hovered.value = false }

  onMounted(() => {
    mounted.value = true
    updateVisibility()
    document.addEventListener('visibilitychange', updateVisibility)
    observer = new IntersectionObserver(([entry]) => {
      inView.value = entry?.isIntersecting ?? false
      if (inView.value) hasStarted.value = true
    }, { threshold: 0.12 })
    if (target.value) observer.observe(target.value)
  })
  onUnmounted(() => {
    observer?.disconnect()
    document.removeEventListener('visibilitychange', updateVisibility)
  })

  return { playing, motionEnabled, paused, hovered, focused, hover, leave }
}
