// https://nuxt.com/docs/api/configuration/nuxt-config
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createI18nLocaleConfig } from './app/i18n/config'

const rootDir = dirname(fileURLToPath(import.meta.url))

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: false },

  alias: {
    '~/types': resolve(rootDir, 'types'),
  },

  modules: [
    '@nuxtjs/i18n',
    '@vueuse/nuxt',
  ],

  css: ['~/assets/scss/main.scss'],

  experimental: {
    payloadExtraction: true,
    renderJsonPayloads: true,
  },

  nitro: {
    compressPublicAssets: true,
    minify: true,
  },

  routeRules: {
    '/home': { redirect: { to: '/', statusCode: 301 } },
    '/work/career-pulse': { redirect: { to: '/work/careerpulse', statusCode: 301 } },
    '/stats': {
      headers: {
        'cache-control': 'private, no-store',
        'x-robots-tag': 'noindex, nofollow',
      },
    },
    '/api/stats/**': {
      headers: {
        'cache-control': 'private, no-store',
        'x-robots-tag': 'noindex, nofollow',
      },
    },
  },

  vite: {
    build: {
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (id.includes('node_modules/gsap')) return 'gsap'
            if (id.includes('node_modules/three')) return 'three'
          },
        },
      },
    },
    optimizeDeps: {
      include: [
        '@vue/devtools-core',
        '@vue/devtools-kit',
        'gsap',
        'gsap/ScrollTrigger',
        'lenis',
        'three',
      ],
    },
    css: {
      preprocessorOptions: {
        scss: {
          additionalData: `
            @use "~/assets/scss/_variables.scss" as *;
            @use "~/assets/scss/_mixins.scss" as *;
          `,
        },
      },
    },
  },

  i18n: {
    restructureDir: 'app/i18n',
    langDir: 'locales',
    defaultLocale: 'nl',
    baseUrl: process.env.NUXT_PUBLIC_SITE_URL || 'https://www.cpwd.nl',
    locales: createI18nLocaleConfig(),
    strategy: 'no_prefix',
    vueI18n: './i18n.config.ts',
    detectBrowserLanguage: false,
  },

  runtimeConfig: {
    imagekitPrivateKey: process.env.IMAGEKIT_PRIVATE_KEY,
    imagekitPublicKey: process.env.IMAGEKIT_PUBLIC_KEY,
    resendApiKey: process.env.RESEND_API_KEY,
    statsPassword: process.env.STATS_PASSWORD || '',
    blobReadWriteToken: process.env.BLOB_READ_WRITE_TOKEN || '',
    contactToEmail: process.env.CONTACT_TO_EMAIL || 'info@cpwd.nl',
    contactFromEmail: process.env.CONTACT_FROM_EMAIL || 'CPWD Contact <noreply@cpwd.nl>',
    contactTurnstileSecretKey: process.env.TURNSTILE_SECRET_KEY
      || (process.env.NODE_ENV !== 'production' ? '1x0000000000000000000000000000000AA' : ''),
    public: {
      imagekitUrlEndpoint: process.env.IMAGEKIT_URL_ENDPOINT,
      siteUrl: process.env.NUXT_PUBLIC_SITE_URL || 'https://www.cpwd.nl',
      turnstileSiteKey: process.env.NUXT_PUBLIC_TURNSTILE_SITE_KEY
        || (process.env.NODE_ENV !== 'production' ? '1x00000000000000000000AA' : ''),
      googleSiteVerification: process.env.NUXT_PUBLIC_GOOGLE_SITE_VERIFICATION || '',
    },
  },

  app: {
    head: {
      htmlAttrs: {
        lang: 'nl',
      },
      title: 'Website laten maken in Nederland | CPWD',
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { name: 'description', content: 'CPWD bouwt maatwerk websites en webapps vanuit Nederland. One-page vanaf €175, bedrijfssite vanaf €325. Vrijblijvende prijsindicatie in de planner.' },
        { name: 'author', content: 'Christoph' },
        { name: 'publisher', content: 'CPWD' },
        { name: 'theme-color', content: '#38965A' },
        { name: 'geo.region', content: 'NL' },
        { name: 'geo.placename', content: 'Netherlands' },
        { name: 'format-detection', content: 'telephone=no' },
        { name: 'robots', content: 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1' },
        { property: 'og:type', content: 'website' },
        { property: 'og:site_name', content: 'CPWD' },
        { property: 'og:locale', content: 'nl_NL' },
        { property: 'og:image', content: 'https://www.cpwd.nl/og-image.jpg' },
        { property: 'og:image:width', content: '1200' },
        { property: 'og:image:height', content: '630' },
        { name: 'twitter:card', content: 'summary_large_image' },
      ],
      link: [
        { rel: 'icon', href: '/favicon.ico', sizes: 'any' },
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' },
        { rel: 'icon', type: 'image/png', sizes: '48x48', href: '/favicon-48.png' },
        { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32.png' },
        { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16.png' },
        { rel: 'apple-touch-icon', sizes: '180x180', href: '/apple-touch-icon.png' },
        { rel: 'manifest', href: '/site.webmanifest' },
        { rel: 'preconnect', href: 'https://ik.imagekit.io' },
        { rel: 'dns-prefetch', href: 'https://ik.imagekit.io' },
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        { rel: 'preload', href: '/assets/Layn.ttf', as: 'font', type: 'font/ttf', crossorigin: '' },
        {
          rel: 'stylesheet',
          href: 'https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500&family=Rajdhani:wght@300;400;500;600;700&family=Share+Tech+Mono&display=swap',
        },
      ],
    },
  },
})
