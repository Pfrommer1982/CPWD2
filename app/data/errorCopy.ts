import type { SiteLocale } from '~~/shared/utils/siteLocale'

interface ErrorPageCopy {
  notFound: { title: string, body: string, signal: string }
  interrupted: { title: string, body: string, signal: string }
  home: string
  work: string
  contact: string
  navigation: string
}

// Error boundaries must remain readable when the i18n plugin itself failed.
// Keep plain strings outside the locale resources transformed by Intlify.
export const ERROR_PAGE_COPY: Record<SiteLocale, ErrorPageCopy> = {
  nl: {
    notFound: {
      title: 'Deze route bestaat niet.',
      body: 'De pagina is verplaatst of het adres klopt niet. Kies hieronder waar je verder wilt.',
      signal: 'ROUTE NOT FOUND',
    },
    interrupted: {
      title: 'Hier loopt de route even vast.',
      body: 'Deze pagina kan op dit moment niet worden geladen. Ga terug naar de homepage of bekijk het werk.',
      signal: 'REQUEST INTERRUPTED',
    },
    home: 'Naar de homepage',
    work: 'Bekijk het werk',
    contact: 'Een vraag? Neem contact op',
    navigation: 'Kies waar je verder wilt',
  },
  en: {
    notFound: {
      title: 'This route does not exist.',
      body: 'The page has moved or the address is incorrect. Choose where you would like to go next.',
      signal: 'ROUTE NOT FOUND',
    },
    interrupted: {
      title: 'This route is temporarily interrupted.',
      body: 'This page cannot be loaded right now. Head to the homepage or explore our work.',
      signal: 'REQUEST INTERRUPTED',
    },
    home: 'Go to the homepage',
    work: 'Explore our work',
    contact: 'A question? Get in touch',
    navigation: 'Choose where to go next',
  },
}
