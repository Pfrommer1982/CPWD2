export default defineNuxtPlugin(() => {
  const router = useRouter()
  const { attribution, capture } = useSiteAttribution()
  let lastPath = ''
  let firstPageview = true
  let attributionCaptured = false
  let timer: ReturnType<typeof setTimeout> | undefined

  function sendHit(body: string) {
    if (navigator.sendBeacon) {
      const queued = navigator.sendBeacon('/api/stats/hit', new Blob([body], { type: 'application/json' }))
      if (queued) return
    }
    void fetch('/api/stats/hit', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body,
      keepalive: true,
    })
  }

  router.afterEach((to) => {
    const path = to.path
    if (path.startsWith('/stats') || path === lastPath) return
    lastPath = path
    if (!attributionCaptured) {
      capture(to.query as Record<string, unknown>)
      attributionCaptured = true
    }
    const entry = firstPageview
    firstPageview = false
    clearTimeout(timer)
    const body = JSON.stringify({
      path,
      source: attribution.value.source,
      campaign: attribution.value.campaign,
      entry,
    })

    if (entry) {
      sendHit(body)
      return
    }
    timer = setTimeout(() => sendHit(body), 250)
  })
})
