import { LANGUAGE_COOKIE, type SiteLocale } from '~~/shared/utils/siteLocale'

export function useLocaleSwitch() {
  const { locale, setLocale } = useI18n()
  const router = useRouter()
  const preference = useCookie<SiteLocale | null>(LANGUAGE_COOKIE, {
    maxAge: 60 * 60 * 24 * 365, sameSite: 'lax', secure: !import.meta.dev,
  })

  async function switchLocale(code: SiteLocale) {
    preference.value = code
    await setLocale(code)
    const route = router.currentRoute.value
    await router.replace({ path: route.path, query: { ...route.query, lang: code }, hash: route.hash })
  }

  return { locale, switchLocale }
}
