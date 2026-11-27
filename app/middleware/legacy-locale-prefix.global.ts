export default defineNuxtRouteMiddleware(async (to) => {
  const match = to.path.match(/^\/en(\/|$)/)
  if (!match) return

  const path = to.path.replace(/^\/en/, '') || '/'
  const localeCookie = useCookie('cpwd_language')
  localeCookie.value = 'en'

  if (import.meta.client) {
    await useNuxtApp().$i18n.setLocale('en')
  }

  return navigateTo(
    { path, query: { ...to.query, lang: 'en' }, hash: to.hash },
    { redirectCode: 301, replace: true },
  )
})
