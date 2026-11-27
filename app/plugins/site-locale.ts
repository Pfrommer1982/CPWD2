import { LANGUAGE_COOKIE, countryLocale, supportedLocale } from '~~/shared/utils/siteLocale'

export default defineNuxtPlugin({
  name: 'site-locale',
  dependsOn: ['i18n:plugin:route-locale-detect'],
  async setup(nuxt) {
    const router = useRouter()
    const i18n = nuxt.$i18n as { locale: Ref<string>, setLocale: (code: 'nl' | 'en') => Promise<void> }
    const preference = useCookie<string | null>(LANGUAGE_COOKIE, {
      maxAge: 60 * 60 * 24 * 365, sameSite: 'lax', secure: !import.meta.dev,
    })
    const headers = useRequestHeaders(['x-vercel-ip-country', 'cf-ipcountry'])
    const automatic = useState('site-country-language', () => countryLocale(headers['x-vercel-ip-country'] || headers['cf-ipcountry']))
    const resolve = (query: unknown) => supportedLocale(query) || supportedLocale(preference.value) || automatic.value
    await i18n.setLocale(resolve(router.currentRoute.value.query.lang))

    if (import.meta.server) {
      useResponseHeader('cache-control').value = 'private, no-store'
      useResponseHeader('vary').value = 'Cookie, X-Vercel-IP-Country, CF-IPCountry'
    }
    addRouteMiddleware('site-country-language', async to => {
      const next = supportedLocale(to.query.lang) || supportedLocale(i18n.locale.value) || resolve(undefined)
      if (i18n.locale.value !== next) await i18n.setLocale(next)
    }, { global: true })
  },
})
