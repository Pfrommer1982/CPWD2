# CPWD

Personal / agency site for CPWD (Nuxt 4).

## Setup

```bash
npm install
cp .env.example .env
```

Fill secrets in `.env` (never commit real keys).

## Scripts

```bash
npm run dev
npm run build
npm run typecheck
npm run i18n:validate
npm run test:leads
```

## Production

```bash
npm run build
npm run preview
```

Lead flow checks use mocked CAPTCHA and mail providers; they never send real email. Production delivery and lead quality still need to be checked against the inbox.

## Language selection

The host's `X-Vercel-IP-Country` (or Cloudflare `CF-IPCountry`) sets the initial language: NL/BE use Dutch, all other or unknown countries use English. No external IP lookup or browser geolocation is used. A manual NL/EN choice is remembered in `cpwd_language`. Explicit `?lang=nl` / `?lang=en` URLs take precedence and are used for canonical/hreflang links and the sitemap. SSR HTML is not shared-cached across countries or preferences.

For a local country check, request the dev server with `X-Vercel-IP-Country: BE` and without a preference cookie. Language switching remains available in the navigation.
