export default defineEventHandler(async (event) => {
  setResponseHeaders(event, {
    'cache-control': 'private, no-store',
  })

  const userAgent = getRequestHeader(event, 'user-agent')
  if (isLikelyBot(userAgent)) return { ok: true }

  const ip = getRequestIP(event, { xForwardedFor: true }) || 'unknown'
  if (!checkStatsAttempt(`action:${ip}`, 60, 60_000)) return { ok: true }

  const raw = await readBody<unknown>(event).catch(() => null)
  const body = raw && typeof raw === 'object' ? raw as {
    action?: unknown
    path?: unknown
    source?: unknown
    campaign?: unknown
  } : null

  const action = normalizeStatsAction(body?.action)
  const path = normalizeStatsPath(body?.path)
  if (!action || !path) return { ok: true }
  if (seenRecently(`action:${ip}:${action}:${path}`)) return { ok: true }

  await recordSiteAction(
    action,
    path,
    normalizeStatsSource(body?.source) ?? undefined,
    normalizeStatsCampaign(body?.campaign) ?? undefined,
  )
  return { ok: true }
})
