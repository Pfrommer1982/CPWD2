export type SiteLocale = 'nl' | 'en'
export const LANGUAGE_COOKIE = 'cpwd_language'

export function supportedLocale(value: unknown): SiteLocale | null {
  return value === 'nl' || value === 'en' ? value : null
}

export function countryLocale(country: unknown): SiteLocale {
  const code = typeof country === 'string' ? country.trim().toUpperCase() : ''
  return code === 'NL' || code === 'BE' ? 'nl' : 'en'
}

export function resolveSiteLocale(query: unknown, preference: unknown, country: unknown): SiteLocale {
  return supportedLocale(query) || supportedLocale(preference) || countryLocale(country)
}

// Stable language URLs are crawlable even when the default page adapts to location.
export function localizedPagePath(path: string, locale: SiteLocale): string {
  return `${path.split(/[?#]/)[0] || '/'}?lang=${locale}`
}
