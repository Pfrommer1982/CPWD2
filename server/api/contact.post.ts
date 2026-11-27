import { Resend } from 'resend'

interface ContactBody {
  name?: string
  email?: string
  message?: string
  website?: string
  turnstileToken?: string
  source?: string
  campaign?: string
  package?: string
}

interface TurnstileResponse {
  success: boolean
  hostname?: string
  action?: string
  'error-codes'?: string[]
}

interface ResendErrorShape {
  message?: string
  name?: string
  statusCode?: number
}

export default defineEventHandler(async (event) => {
  const config = useRuntimeConfig()
  const raw = await readBody<unknown>(event)
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) {
    throw createError({ statusCode: 400, statusMessage: 'Invalid request' })
  }
  const body = raw as ContactBody

  if (body.website) {
    return { success: true }
  }

  await verifyTurnstile(body.turnstileToken, config.contactTurnstileSecretKey, config.public.siteUrl, import.meta.dev)

  const { name, email, message } = body

  if (typeof name !== 'string' || typeof email !== 'string' || typeof message !== 'string'
    || !name.trim() || !email.trim() || !message.trim()
    || name.length > 120 || email.length > 254 || message.length > 5000) {
    throw createError({ statusCode: 400, statusMessage: 'Alle velden zijn verplicht' })
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(email)) {
    throw createError({ statusCode: 400, statusMessage: 'Ongeldig e-mailadres' })
  }

  const payload = {
    name: name.trim(),
    email: email.trim(),
    message: message.trim(),
  }

  const toAddress = config.contactToEmail || 'info@cpwd.nl'
  const fromAddress = config.contactFromEmail || 'CPWD Contact <noreply@cpwd.nl>'
  const packageNames: Record<string, string> = { 'one-page': 'One-page website', business: 'Bedrijfswebsite', portfolio: 'Portfolio', webshop: 'Webshop', webapp: 'Webapp' }
  const packageName = typeof body.package === 'string' && Object.hasOwn(packageNames, body.package) ? packageNames[body.package] : '-'
  const source = normalizeStatsSource(body.source) || 'direct'
  const campaign = normalizeStatsCampaign(body.campaign) || '-'
  const safeName = escapeHtml(payload.name)
  const safeEmail = escapeHtml(payload.email)
  const safeMessage = escapeHtml(payload.message).replace(/\n/g, '<br>')

  if (!config.resendApiKey || config.resendApiKey.includes('xxxx')) {
    if (import.meta.dev) {
      console.info('[contact] dev mode - no Resend key, logged message:', payload)
      return { success: true }
    }
    throw createError({ statusCode: 503, statusMessage: 'Contactformulier is tijdelijk niet beschikbaar' })
  }

  const resend = new Resend(config.resendApiKey)

  const { error } = await resend.emails.send({
    from: fromAddress,
    to: toAddress,
    replyTo: payload.email,
    subject: `Nieuw bericht van ${payload.name}`,
    html: `
      <h2>Nieuw contactbericht</h2>
      <p><strong>Naam:</strong> ${safeName}</p>
      <p><strong>Email:</strong> ${safeEmail}</p>
      <p><strong>Interesse:</strong> ${escapeHtml(packageName || '-')}</p>
      <p><strong>Bron:</strong> ${escapeHtml(source)} · <strong>Campagne:</strong> ${escapeHtml(campaign)}</p>
      <p><strong>Bericht:</strong></p>
      <p>${safeMessage}</p>
    `,
  })

  if (error) {
    const resendError = error as ResendErrorShape
    console.error('[contact] Resend error:', resendError)

    const domainUnverified = resendError.message?.includes('domain is not verified')

    if (import.meta.dev && domainUnverified) {
      console.warn('[contact] Resend domain not verified - logged message in dev instead of email')
      console.info('[contact]', payload)
      return { success: true }
    }

    if (domainUnverified) {
      throw createError({
        statusCode: 503,
        statusMessage: 'E-mail verzenden is nog niet geconfigureerd. Probeer het later opnieuw of mail direct naar info@cpwd.nl',
      })
    }

    throw createError({ statusCode: 502, statusMessage: 'Verzenden mislukt. Probeer het later opnieuw.' })
  }

  await recordSiteEvent('contact', {
    source: normalizeStatsSource(body.source) ?? undefined,
    campaign: normalizeStatsCampaign(body.campaign) ?? undefined,
  }).catch(() => undefined)
  return { success: true }
})

async function verifyTurnstile(token: string | undefined, secret: string, siteUrl: string, isDev: boolean) {
  if (!secret || typeof token !== 'string' || !token || token.length > 4096) {
    throw createError({ statusCode: 400, statusMessage: 'Botcontrole kon niet worden bevestigd. Vernieuw de pagina en probeer het opnieuw.', data: { code: 'captcha' } })
  }

  let result: TurnstileResponse
  try {
    result = await $fetch<TurnstileResponse>('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST',
      body: { secret, response: token },
    })
  } catch {
    throw createError({ statusCode: 503, statusMessage: 'Botcontrole is tijdelijk niet beschikbaar. Probeer het later opnieuw.', data: { code: 'captcha' } })
  }

  let expectedHostname = ''
  try {
    expectedHostname = new URL(siteUrl).hostname
  } catch {
    // If the public URL is misconfigured, do not accept an unbound hostname.
  }

  const isCloudflareTestSecret = isDev && secret === '1x0000000000000000000000000000000AA'
  const allowedHostnames = isDev ? [expectedHostname, 'localhost', '127.0.0.1'] : [expectedHostname]
  const invalidRealWidget = !isCloudflareTestSecret
    && (result.action !== 'contact' || !expectedHostname || !allowedHostnames.includes(result.hostname || ''))

  if (!result.success || invalidRealWidget) {
    throw createError({ statusCode: 400, statusMessage: 'Botcontrole verlopen of ongeldig. Vernieuw de controle en probeer het opnieuw.', data: { code: 'captcha' } })
  }
}

function escapeHtml(value: string) {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;')
}
