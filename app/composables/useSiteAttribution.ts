export interface SiteAttribution {
  source: string
  campaign: string
}

function safeTag(value: unknown, maxLength: number): string {
  if (typeof value !== 'string') return ''
  const tag = value.trim().toLowerCase()
  if (!tag || tag.length > maxLength || !/^[a-z0-9][a-z0-9._-]*[a-z0-9]$|^[a-z0-9]$/.test(tag)) return ''
  return tag
}

export function useSiteAttribution() {
  const attribution = useState<SiteAttribution>('site-attribution', () => ({
    source: 'direct',
    campaign: '',
  }))

  function capture(query: Record<string, unknown> = {}) {
    if (!import.meta.client) return attribution.value

    const sourceTag = safeTag(query.utm_source, 80)
    const campaign = safeTag(query.utm_campaign, 48)
    let referrerSource = ''

    if (document.referrer) {
      try {
        const referrer = new URL(document.referrer)
        if (referrer.hostname && referrer.hostname !== window.location.hostname) {
          referrerSource = safeTag(referrer.hostname.replace(/^www\./i, ''), 80)
        }
      } catch {
        // Ignore invalid referrer values; never send a full URL.
      }
    }

    attribution.value = {
      source: sourceTag || referrerSource || 'direct',
      campaign,
    }
    return attribution.value
  }

  return { attribution, capture }
}

export function trackSiteAction(action: string) {
  if (!import.meta.client) return

  const route = useNuxtApp().$router.currentRoute.value
  const { attribution } = useSiteAttribution()
  const body = JSON.stringify({
    action,
    path: route.path,
    source: attribution.value.source,
    campaign: attribution.value.campaign,
  })

  if (navigator.sendBeacon) {
    const queued = navigator.sendBeacon(
      '/api/stats/action',
      new Blob([body], { type: 'application/json' }),
    )
    if (queued) return
  }

  void fetch('/api/stats/action', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body,
    keepalive: true,
  }).catch(() => undefined)
}
