from pathlib import Path
from html import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
import json
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Helvetica', '/System/Library/Fonts/Supplemental/Arial.ttf'))
pdfmetrics.registerFont(TTFont('Helvetica-Bold', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'))
pdfmetrics.registerFontFamily('Helvetica', normal='Helvetica', bold='Helvetica-Bold', italic='Helvetica', boldItalic='Helvetica-Bold')

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
SOURCES = [
 ('1', 'Nielsen Norman Group - Tagline Blues (2001)', 'https://www.nngroup.com/articles/tagline-blues-whats-the-site-about/'),
 ('2', 'Nielsen Norman Group - About Us: drie onderzoeksrondes (2019)', 'https://www.nngroup.com/articles/about-us-information-on-websites/'),
 ('3', 'GOV.UK Design System - Question pages', 'https://design-system.service.gov.uk/patterns/question-pages/'),
 ('4', 'Nielsen Norman Group - The Role of Animation and Motion in UX (2020)', 'https://www.nngroup.com/articles/animation-purpose-ux/'),
 ('5', 'web.dev / Vodafone - gecontroleerde performanceproef (2021)', 'https://web.dev/case-studies/vodafone'),
 ('6', 'Unbounce - Conversion Benchmark Report 2024', 'https://unbounce.com/conversion-benchmark-report/'),
 ('7', 'Google Search Console - How are you performing on Google?', 'https://support.google.com/webmasters/answer/10268906?hl=en'),
]
pages = []
def page(kicker, title, blocks):
    pages.append((kicker, title, blocks))
def p(text): return ('p', text)
def h(text): return ('h', text)
def box(text): return ('box', text)
def table(headers, rows): return ('table', [headers] + rows)

page('01 / BESLUIT', 'Van portfolio naar eerste klanten', [
 box('Advies: bouw CPWD om tot een heldere verkooproute voor een afgebakend website-aanbod. Laat een bezoeker direct zien: dit past bij mij, dit krijg ik, dit kost het ongeveer en zo vraag ik het aan.'),
 p('Aanbevelingsrapport voor Christoph / CPWD. Datum: 27 november 2026. Doel: echte, passende aanvragen en uiteindelijk betaalde opdrachten. Een klik, formulierstart of spambericht telt niet als klant.'),
 h('De belangrijkste verandering'),
 p('De huidige homepage bewijst vooral dat je technisch en visueel veel kunt. De eerste knop leidt naar uitleg over effectieve websites. De sectie daarna spreekt iemand met een slecht converterende site aan. Dat is geen duidelijke reden om jou nu een eerste website te laten bouwen. Vervang deze route door aanbod, controleerbaar werk, een persoonlijke kennismaking en een kleine eerste stap.'),
 h('Mijn aanbevolen startpositie'),
 p('Werkhypothese: richt de hoofdpagina eerst op zelfstandige dienstverleners die een professionele eerste of vernieuwde website zoeken. Een compacte bedrijfswebsite sluit aan op je bestaande prijzen, je persoonlijke werkwijze en een overzichtelijke eerste opdracht. Dit is een commerciële keuze om te testen, geen bewezen beste niche. Kies binnen deze groep later één segment op basis van gesprekken en aanvragen.'),
 h('Eerst uitvoeren'),
 p('1. Aanvraagknop en concreet aanbod bovenaan. 2. Wachtanimatie uit het verzendpad. 3. Eerlijk bewijs en Christoph als aanspreekpunt. 4. Aanvragen en kwaliteit meetbaar maken. 5. Gerichte bezoekers naar die route brengen.'),
 h('Wat wel en niet is vastgesteld'),
 p('Review van publieke Nuxt-routes, gedeelde layouts, NL/EN-teksten, projecten, prijslogica, formulieren, verzend-API’s, statistieken en SEO. De lokale homepage is ook in de browser bekeken. Geen productieanalytics, Search Console, inbox, afleverrapport of veldmeting beschikbaar. De lokale teller bevat testverkeer (126 pageviews, 2 contactevents); dit zijn geen vastgestelde leads. De websitecode is voor dit rapport niet aangepast.'),
])

page('02 / ONDERBOUWING', 'Wat onderzoek hier wél zegt', [
 table(['Bron en soort bewijs', 'Betekenis voor CPWD'], [
 ['[1] NN/g, usability-expertise over taglines', 'Zeg concreet wat je verkoopt en waarom het past. "Scherp ontworpen" onderscheidt nauwelijks.'],
 ['[2] NN/g, kwalitatief onderzoek: 70+ gebruikers, drie rondes', 'Maak de persoon en werkwijze zichtbaar. Toon echt werk en verifieerbare informatie.'],
 ['[3] GOV.UK, ontwerprichtlijn voor formulieren', 'Vraag alleen noodzakelijke informatie; maak optionele velden herkenbaar.'],
 ['[4] NN/g, richtlijn over animatie', 'Beweging ondersteunt feedback en oriëntatie; laat haar geen taak ophouden.'],
 ['[5] Vodafone, A/B-test in e-commerce', 'Performance kan commercieel relevant zijn. Meet ook jouw echte ervaring.'],
 ['[6] Unbounce, platformbenchmark', 'Kanaal, doelgroep en conversiedefinitie bepalen de uitkomst. Geen universeel CPWD-doel.'],
 ['[7] Google, productdocumentatie', 'Gebruik zoekimpressies, klikken en zoektermen om bereik en zoekintentie te onderzoeken.'],
 ]),
 h('Sterkte en beperkingen'),
 p('De NN/g-bevindingen onderbouwen ontwerpkeuzes, niet een gegarandeerde omzetstijging. De About Us-studies betroffen verschillende organisaties en voornamelijk de VS. GOV.UK gaat over diensten, niet specifiek Nederlandse webdesignverkoop. Het advies voor CPWD blijft een toepassing op basis van deze codebase.'),
 p('Vodafone rapporteerde bij een gecontroleerde proef 31% betere LCP en 8% meer verkopen. Dat is bewijs in die context; het is geen voorspelling voor CPWD. De kunstmatige wachttijd in jouw formulier is bovendien een ander probleem dan laadtijd. [5]'),
 p('Unbounce rapporteert een mediaan van 6,6% over verschillende soorten landingspagina’s. De dataset bevat ruim 41.000 pagina’s. Dat percentage is geen goede norm voor betaalde webdesignopdrachten en kan ook andere conversieacties bevatten. Gebruik je eigen passende aanvragen als maatstaf. [6]'),
 box('Bewijslabels in dit rapport: VASTGESTELD = zichtbaar in code of lokale browser. HYPOTHESE = aannemelijke invloed op gedrag, nog te testen. ONBEKEND = vereist productiegegevens of informatie van jou.'),
])

page('03 / DIAGNOSE', 'De grootste lekken in de huidige route', [
 table(['Prioriteit / bewijs', 'Bevinding en gerichte ingreep'], [
 ['P0 / vastgesteld', 'HeroSection.vue: primaire link gaat naar #website-clarity. Maak "Vraag een voorstel aan" primair; werk blijft secundair.'],
 ['P0 / vastgesteld', 'HomeConversionSection.vue + homeConversion.json: uitleg voor een website-eigenaar. Vervang dit door wat CPWD voor de koper levert.'],
 ['P0 / vastgesteld', 'ContactJourneySection.vue: API-call begint pas na prepare/encrypt/hash. Verzend direct nadat validatie en Turnstile klaar zijn.'],
 ['P1 / vastgesteld', 'AppLoader.vue in default.vue: circa 1,5 sec plus 0,8 sec overgang voor eerste bezoek. Haal de verplichte intro uit kooproutes.'],
 ['P1 / hypothese', 'IP/VPN/access-HUD en geredigeerd dossier kunnen onveilig of afstandelijk voelen. Houd de visuele identiteit, schrap de bezoekerinspectie.'],
 ['P1 / vastgesteld', 'Diensten presenteren zes disciplines; taal wisselt tussen ik, wij en team. Maak één hoofdproduct en één eerlijk aanspreekpunt herkenbaar.'],
 ['P1 / vastgesteld', 'Events meten vier homepage-acties en verzonden aanvragen. Formulierstart, fouten, prijsacties en kwalificatie ontbreken. Breid gericht uit.'],
 ]),
 h('De vertraging is concreet'),
 p('De standaardtijden in useContactTransmitAnimation.ts tellen op tot ongeveer 10,4 seconden vóór de netwerkcall. runTransmitPhase voegt minimaal 3,4 seconden toe aan de bevestiging; daarna volgt nog 3,2 seconden tot feedback. Dus circa 13,8 seconden tot de complete-status en 17 seconden tot vervolgfeedback, bij een snelle API. Dit is codeanalyse, geen stopwatchmeting; trage frames, CAPTCHA en netwerk komen daar mogelijk bij.'),
 p('De animatie maakt willekeurige sleuteltekst en een pseudoHash. Het formulier verstuurt daarna de gewone payload via de API. Presenteer dit niet als extra berichtversleuteling. HTTPS blijft de werkelijke transportbeveiliging.'),
 h('Wat ik juist zou behouden'),
 p('De persoonlijke contactpagina is in de nieuwste wijzigingen al ingekort. Het formulier vraagt slechts naam, e-mail en bericht. Prijzen zijn zichtbaar zonder verplichte wizard. Er zijn live projectlinks, prijsdata op één plek, SSR/SEO, i18n en serverevents na een succesvolle mail-API-respons. Bouw hierop door; een volledige frameworkmigratie is niet nodig.'),
])

page('04 / AANBOD', 'Maak de eerste aankoop begrijpelijk', [
 h('Hoofdaanbod'),
 box('Een overzichtelijke website voor jouw diensten. Persoonlijk ontworpen en gebouwd door Christoph, met vooraf een vaste offerte.'),
 p('Een zelfstandige dienstverlener moet direct kunnen herkennen: ik kan mijn diensten tonen, werk laten zien en aanvragen ontvangen zonder zelf een webproject te hoeven uitzoeken. Dat is specifieker dan "Full scope. Eén bureau." Webapps, sound design en uitgebreide motion blijven beschikbaar op verdiepingspagina’s, maar krijgen niet dezelfde aandacht in de eerste kooproute. [1]'),
 h('Prijsstructuur: eerst scope verduidelijken'),
 p('De huidige bron bevat one-page vanaf €175, bedrijfswebsite vanaf €325 voor drie pagina’s, portfolio vanaf €250, webshop vanaf €500 en webapp vanaf €625. Verlaag deze bedragen niet verder om respons af te dwingen. Onderzoek eerst of bezoeker, aanbod en scope bij elkaar passen. Dat lage prijzen vertrouwen kunnen beïnvloeden is hier een hypothese, geen gevonden oorzaak.'),
 p('Belangrijk: de planner rekent een contactformulier als €35 extra. Schrijf dus niet dat een bedrijfswebsite van €325 automatisch een formulier bevat. Definieer eerst een leverbaar pakket: paginalimiet, contactmogelijkheid, mobiel ontwerp, feedbackronde(s), contentaanlevering, eigendom, support en oplevering. Laat de publieke belofte exact aansluiten op projectPricing.ts, planner en offerte.'),
 h('Direct bruikbare prijstekst'),
 box('Bedrijfswebsite vanaf €325. Een basis met drie pagina’s om je diensten, verhaal en werk te laten zien. Extra functies en contenthulp bespreek ik vooraf met je. Je ontvangt een vaste offerte voordat ik begin.'),
 p('Vermeld de btw-status pas nadat die is bevestigd; deze is niet vastgesteld in de onderzochte prijsconfiguratie. Hosting via CPWD staat op €35 per jaar en is optioneel. Noem wat onderhoud wel en niet omvat. Wijzig geen prijzen zonder ook planner, FAQ, metadata en schema te synchroniseren.'),
 h('Een kleine eerste stap'),
 p('Primair aanbod van de CTA: een vrijblijvend voorstel op basis van een korte omschrijving, geen verplicht traject of uitgebreide briefing. De planner blijft voor wie zelf wil rekenen. Beloof geen gratis uitgewerkt ontwerp, gegarandeerde klanten of schaarste die niet klopt. Een reactietermijn alleen tonen als je deze kunt nakomen.'),
])

page('05 / HOMEPAGE', 'Nieuwe opbouw en concrete teksten', [
 table(['Volgorde', 'Inhoud en functie'], [
 ['1. Hero', 'Voor wie, welk product, vanafprijs, aanvraagknop. Direct leesbaar zonder intro of scrollanimatie.'],
 ['2. Kort bewijs', 'Twee echte projecten met screenshot, jouw bijdrage, live link en eerlijk projecttype.'],
 ['3. Aanbod', 'Wat de bedrijfswebsite bevat en waar meerwerk begint. Link naar prijzen.'],
 ['4. Werkwijze', 'Kort afstemmen > vaste offerte > ontwerp en bouw > samen controleren en live.'],
 ['5. Persoon', 'Christoph als contactpersoon, echte foto indien beschikbaar, relevante ervaring.'],
 ['6. Koopvragen', 'Kosten, content, planning, aanpassen, eigendom en wat gebeurt na aanvragen.'],
 ['7. Aanvraag', 'Korte uitnodiging, compacte aanvraag of directe contactlink, normale footer.'],
 ]),
 h('Hero - voorgestelde NL-copy'),
 box('WEBSITES VOOR ZELFSTANDIGE DIENSTVERLENERS<br/><b>Een professionele website voor jouw diensten.</b><br/>Ik ben Christoph. Ik ontwerp en bouw een overzichtelijke website waarop mensen zien wat je doet, je werk bekijken en contact opnemen. Je krijgt vooraf een vaste offerte.<br/><b>Vraag een voorstel aan</b> &nbsp; | &nbsp; Bekijk mijn werk<br/>Bedrijfswebsite vanaf €325. Eerst afstemmen, daarna beslissen.'),
 h('Vervanger voor de huidige conversie-uitleg'),
 p('<b>Van jouw verhaal naar een website die klaar is voor aanvragen.</b> Je hoeft geen technisch plan aan te leveren. Vertel wat je doet en voor wie. Ik help je dat te vertalen naar een heldere indeling, een passend ontwerp en een werkende website. Drie blokken: Je diensten helder in beeld / Je werk als bewijs / Een duidelijke contactmogelijkheid. De precieze uitvoering staat vooraf in je offerte.'),
 h('Visuele richting'),
 p('Behoud donker, groen accent, sterke typografie en werkbeelden. Geef CTA’s vaste zichtbaarheid en contrast. Maak commerciële tekst meteen leesbaar; geen geredigeerde koopinformatie. Verplaats grote experimenten naar projectcases. De marquee en MotionSection hoeven geen eigen homepagehoofdstuk. Deze opbouw is een ontwerpvoorstel, geen reeds bewezen winnaar.'),
])

page('06 / VERTROUWEN', 'Bewijs zonder klanten te verzinnen', [
 h('Eerst de projectstatus eerlijk maken'),
 p('Accurate Black en CareerPulse zijn bruikbaar als bewijs van uitvoering. De code bevat formuleringen als "de klant vroeg", maar jij geeft aan nog geen klanten te hebben. Markeer ieder project daarom pas als klantwerk als dat klopt. Alternatieven: eigen product, onbetaald project, samenwerking of concept. Bij eigen werk toon je wat je bouwde, zonder een opdrachtgever of klantresultaat te suggereren.'),
 p('Casekaart: projectnaam + type + voor wie het product is + jouw bijdrage + werkende demo. Voor CareerPulse kun je de CV-studio en vacatures tonen. Voor Accurate Black het artiesten- en releasebeheer. Dat bewijst functionaliteit; het bewijst nog geen groei in omzet of aanvragen.'),
 h('Publiceer geen onbewezen referenties'),
 p('common.json bevat citaten van Sarah Chen/Aurora en Marcus Webb/Vertex Brand, inclusief conversieclaims. TestimonialsSection.vue kan ze renderen, maar de huidige homepage mount deze component niet. Dus: geen vastgesteld zichtbaar testimonialprobleem, wél een risico bij hergebruik. Verwijder of blokkeer deze gegevens zolang bron en toestemming niet aantoonbaar zijn. Geen vervangende verzonnen reviews. [2]'),
 h('Laat zien wie verantwoordelijk is'),
 box('Aangenaam, ik ben Christoph.<br/>Bij CPWD spreek je met de persoon die je website ontwerpt en bouwt. We stemmen eerst af wat je nodig hebt. Daarna ontvang je een vaste offerte en spreken we af hoe we ontwerp, feedback en livegang aanpakken.'),
 p('Toon een echte foto en verifieerbare ervaring als je die wilt delen. Gebruik certificeringen alleen met correcte naam en bewijs. Maak bedrijfsgegevens vindbaar waar beschikbaar; verzin geen adres, teamleden of KvK-nummer. Gebruik één persoonlijke stem op home, over, diensten, contact en footer. [2]'),
 h('Vertrouwen vóór technische theater'),
 p('Verwijder IP/provider/VPN en "ACCESS GRANTED" uit de commerciële hero. De huidige visitor-context-route kan een publiek IP naar ipapi.is sturen voor netwerkverrijking. Dat is geen koopargument. Mijn verwachting dat het wantrouwen kan oproepen is een hypothese; de code bewijst alleen het gedrag. Als de functie verdwijnt: verwijder ook de fetch en beoordeel de bijbehorende privacytekst.'),
])

page('07 / ROUTES EN FORMULIER', 'Maak reageren eenvoudig en betrouwbaar', [
 table(['Route', 'Aanbevolen verandering'], [
 ['Home / navigatie', 'Duidelijke aanvraagknop naast Werk en Prijzen. Geen meerdere even luide hoofddoelen.'],
 ['Prijzen / planner', 'Behoud zichtbare vanafprijzen en optionele wizard. Maak bij de bedrijfswebsite een directe aanvraag mogelijk met vooraf ingevuld pakket.'],
 ['Werk / case', 'Na relevante projectuitleg: "Ook een website voor jouw diensten? Vraag een voorstel aan." Niet alleen naar het volgende project sturen.'],
 ['Diensten', 'Begin met website-aanbod, scope en proces. Technische disciplines als verdieping.'],
 ['Over', 'Persoon, werkwijze en onderbouwing zichtbaar zonder dossier te ontgrendelen.'],
 ['FAQ / artikelen', 'Beantwoord koopbezwaren en bied een passende vervolgstap. Het artikel over conversie kan blijven, maar wordt geen primaire homepagebestemming.'],
 ['Privacy / voorwaarden', 'Laat aansluiten op werkelijke tracking, formulierverwerking, hosting en bedrijfsgegevens. Geen marketingclaims toevoegen.'],
 ]),
 h('Contactcopy die de volgende stap verklaart'),
 box('<b>Vertel me wat je wilt laten bouwen.</b><br/>Een paar zinnen is genoeg: wat doe je en wat moet je website laten zien? Je hoeft nog geen complete briefing te hebben.<br/>Naam / E-mail / Wat heb je nodig?<br/><b>Vraag een voorstel aan</b><br/>Ik lees je aanvraag en mail je terug met een voorstel of een paar gerichte vragen. Je zit nog nergens aan vast.'),
 p('De bestaande belofte van antwoord binnen 24 uur op werkdagen mag blijven als die haalbaar is. Maak succesfeedback blijvend zichtbaar: "Je aanvraag is verstuurd. Ik reageer binnen ...". Noem niet dat een e-mail is afgeleverd als alleen de verzendprovider de opdracht heeft geaccepteerd.'),
 h('Technische acceptatie'),
 p('Start POST /api/contact onmiddellijk na geldige invoer en CAPTCHA; geen decoratieve timer. Toon loading, voorkom dubbelklikken, behoud invoer bij fout en geef een mailalternatief. Laat Turnstile en servervalidatie intact. Test verlopen token, onbereikbare CAPTCHA, Resend-fout, ontbrekende configuratie en mobiele bediening. Vraag geen verplicht telefoonnummer of bedrijf als je dit niet nodig hebt. [3][4]'),
])

page('08 / BEREIK EN METEN', 'Zonder geschikte bezoekers geen opdrachten', [
 h('Bereik en conversie apart diagnosticeren'),
 p('Weinig relevante bezoeken: werk aan distributie. Wel bezoeken, geen CTA-klikken: aanbod of vertrouwen onderzoeken. Wel formulierstarts, geen verzonden aanvragen: frictie of techniek. Wel aanvragen, geen passende gesprekken: doelgroep en prijsverwachting. Wel gesprekken, geen opdrachten: voorstel, scope en opvolging. Het ontwerp kan niet zelfstandig ontbrekende vraag of bezoekers oplossen.'),
 h('Een uitvoerbare eerste distributieproef'),
 p('Kies één concreet segment binnen zelfstandige dienstverleners waarvoor je werk kunt uitleggen. Maak één passende pagina, bijvoorbeeld /website-voor-dienstverleners, met aanbod, voorbeeld en aanvraag. Gebruik deze bij persoonlijke introducties, warme contacten, een relevant portfolio-bericht en samenwerkingen met ontwerpers of tekstschrijvers. Dit is een voorgestelde proef; er zijn geen berichten verstuurd en geen advertentiebudgetten ingezet.'),
 p('Gebruik aparte campagnecodes per kanaal. Publiceer liever één inhoudelijk sterke commerciële pagina dan tientallen generieke plaatsnaam- of SEO-pagina’s. Bekijk in Search Console of er impressies en klikken zijn op relevante koopvragen. Titels, interne links en inhoud optimaliseren op daadwerkelijke zoekintentie. Verwacht geen gegarandeerde rankings of direct SEO-resultaat. [7]'),
 h('Meetplan dat past bij weinig verkeer'),
 table(['Signaal', 'Implementatie / interpretatie'], [
 ['CTA / prijsactie / casecontact', 'Uitbreiden via trackSiteAction én serverallowlist. Naam en positie vastleggen, geen vrije invoer.'],
 ['form_start / submit / error', 'Start maximaal eenmaal per paginabezoek; aparte foutcodes voor CAPTCHA en verzending, zonder persoonsgegevens.'],
 ['request_accepted', 'Server telt pas na acceptatie door Resend; dit is nog geen bezorging of gekwalificeerde lead.'],
 ['Gekwalificeerd / voorstel / gewonnen', 'Handmatig klein leadlog: echte vraag, passend project, contacteerbaar, geen spam of eigen test.'],
 ['Bron / campagne', 'Bestaande attribution behouden en meesturen in de interne aanvraagmail, zodat kwaliteit aan bron te koppelen is.'],
 ]),
 p('De huidige teller is geen uniekebezoekers- of sessieanalytics: paginaweergaven en entry-events kunnen herladen of gemist worden. Noem aanvragen/pageviews dus geen bezoekersconversie. Gebruik consistente broncohorten en vermeld de meetbasis. Gebruik geen bezoekers-ID’s of sessietracking zonder eerst een bewuste privacykeuze te maken.'),
])

page('09 / UITVOERING', 'Wijzigingen die direct te bouwen zijn', [
 table(['Werkpakket', 'Bestanden en gereed-criterium'], [
 ['A / P0 / 4-7 uur', 'HeroSection.vue, HomeConversionSection.vue, index.vue en NL/EN hero/homeConversion. Productgerichte hero; directe aanvraagroute; werk secundair. Prijzen uit centrale data.'],
 ['B / P0 / 4-7 uur', 'ContactJourneySection.vue, useContactTransmitAnimation.ts, contact.json, contact.post.ts. Directe POST, blijvende status, foutinvoer behouden, betrouwbare validatie.'],
 ['C / P1 / 6-10 uur', 'AppLoader.vue, default.vue, HeroGlobe.vue, visitor-context-route, AboutSection/AboutHookTerminal, services/common/about locales. Geen verplichte intro of inspectie-HUD; persoonlijke stem en eerlijk bewijs.'],
 ['D / P1 / 5-9 uur', 'project-estimator.vue, projectPricing.ts, EstimatorRequestForm.vue, work/[slug], projects.ts en SEO-schema. Scope consistent, pakket doorgeven, commerciële case-CTA.'],
 ['E / P0-P1 / 5-9 uur', 'useSiteAttribution.ts, stats.client.ts, stats/action.post.ts, siteStats.ts, beide aanvraag-API’s en stats.vue. Events/allowlist/UI tegelijk; fouttypen en bron zichtbaar.'],
 ['F / P2 / 4-8 uur', 'Eén nieuwe doelgroep-pagina, sitemap.xml.ts en passende metadata/links. Pas na keuze voor doelgroep en aanbod.'],
 ]),
 p('Raming: 28-50 werkuren inclusief gerichte verificatie, geen offerte of doorlooptijdbelofte. Externe content zoals foto, projectstatus en prijsvoorwaarden kan de scope wijzigen. A en B zijn onafhankelijk van een nieuwe database of extern platform. Voer eerst die kleine versie uit; bouw F pas als de doelgroepkeuze onderbouwd is.'),
 h('Meetbaarheid en betrouwbaarheid horen bij de patch'),
 p('De statistiekopslag doet read-modify-write op één bestand/blob met een proceslokale queue. Meerdere serverinstanties kunnen elkaars updates overschrijven. Fallback naar geheugen kan tellingen verliezen. Voor trendindicatie bruikbaar met waarschuwing; voor betrouwbare campagnekosten later atomische opslag of een passend analyticsproduct gebruiken. De inbox/leadadministratie blijft leidend voor echte opdrachten.'),
 h('Wat vóór publicatie klopt moet zijn'),
 p('Nog te bevestigen: projecttypen en jouw rol; definitieve pakketinhoud en btw-status; beschikbare reactietijd; echte portretfoto/bedrijfsgegevens; eerste doelgroep. Dit zijn geen redenen om technische voorbereidingen te stoppen. Conceptcopy, route en events kunnen direct worden gebouwd. Publiceer feitelijke claims pas na controle.'),
])

page('10 / VALIDATIE', 'Eerst bruikbaar, daarna resultaat aantonen', [
 h('Releasecontrole'),
 p('NL en EN, desktop en mobiel: aanbod/prijs/CTA meteen begrijpelijk; aanvraag bereikbaar zonder wizard; werklinks en contactprefill kloppen; toetsenbord en reduced motion werken; kritieke inhoud blijft zonder animatie zichtbaar. Draai typecheck, i18n:validate en productiebuild. Test na wijzigingen ook echt de productieconfiguratie.'),
 p('Voeg één gerichte integratiecontrole toe: bij geldige invoer wordt de API zonder kunstmatige wachttijd gestart; dubbelklikken geeft geen dubbele aanvraag; fout geeft behoud van invoer; een succesvolle providerrespons telt eenmaal. Gebruik mocks in ontwikkeling. Doe een gecontroleerde productieproef naar je eigen inbox pas bij implementatie en stem die test expliciet af. Een dev-success kan namelijk alleen gelogd zijn, zonder e-mail.'),
 h('Eerste 30 dagen: leren met weinig verkeer'),
 table(['Moment', 'Werk en beslisregel'], [
 ['Start', 'Leg huidige productiebronnen en meetdefinities vast. Los duidelijke blokkades direct op; wacht niet op een perfecte baseline.'],
 ['Week 1', 'Publiceer werkpakketten A en B plus minimaal meetpakket; vraag vijf mensen uit de doelgroep wat je verkoopt, voor wie en wat de volgende stap is. Kwalitatieve feedback, geen statistisch bewijs.'],
 ['Week 2', 'Start één gerichte distributieproef en noteer kanaal, introducties, relevante bezoeken en reacties. Houd het aanbod stabiel.'],
 ['Week 3', 'Bekijk waar de route stopt. Herstel formulierproblemen; verbeter aanbod bij onbegrip; stel doelgroep bij bij ongeschikte aanvragen.'],
 ['Week 4', 'Beoordeel passende aanvragen, gesprekken, voorstellen en gewonnen werk per bron. Bij te weinig verkeer: verleng de proef en verbeter distributie.'],
 ]),
 p('Begin niet met een A/B-test over meerdere kleine tekstvarianten bij enkele tientallen bezoeken. Daarvoor ontbreekt waarschijnlijk het volume. Stel vooraf één hypothese en een meetperiode vast, noteer gelijktijdige wijzigingen en interpreteer een voor/na-verschil voorzichtig. Geen willekeurig percentage als succesgarantie.'),
 h('Hoofdmetric'),
 box('Passende aanvragen per bron, gevolgd door gesprekken, voorstellen en betaalde opdrachten. Een goede eerste uitkomst is bewijs van één werkende acquisitieroute die je kunt herhalen. Meer CTA-klikken zonder passende aanvragen is geen eindresultaat.'),
 p('Mijn volgorde: maak vandaag de route aanvraagbaar, maak je aanbod herkenbaar, toon eerlijk werk, en breng daarna gericht mensen naar die pagina. Pas op basis van hun gedrag verder aan.'),
])

page('11 / NASLAG', 'Bronnen en vindplaatsen', [
 p('Bronnen online gecontroleerd op 27 november 2026. Onderzoek en benchmarks verschillen in doelgroep en methode. De aanbevelingen voor CPWD zijn expliciet een toepassing, niet een onderzoeksuitkomst over jouw eigen website.'),
 *[p(f'<b>[{n}] {title}</b><br/><link href="{url}" color="#237447">{url}</link>') for n,title,url in SOURCES],
 h('Code-ankers voor de eerste implementatie'),
 p('app/components/sections/HeroSection.vue:77 - uitlegroute als CTA.<br/>app/components/sections/ContactJourneySection.vue:106 - animatiefasen vóór POST.<br/>app/composables/useContactTransmitAnimation.ts:246 - vaste fasevertragingen.<br/>app/components/ui/AppLoader.vue:16 - verplichte introductieduur.<br/>app/layouts/default.vue:22 - loader wordt daadwerkelijk gebruikt.<br/>server/utils/siteStats.ts:19 - beperkte action-allowlist.<br/>app/i18n/locales/nl/common.json:32 - onbevestigde testimonials.<br/>app/i18n/locales/nl/services.json:14 - claim "één team".<br/>app/components/seo/SiteSchema.vue:69 - priceRange gebruikt basisbedragen; maak duidelijk dat dit geen maximumprojectprijs is.'),
 p('Ook meenemen: NL/EN-varianten, app/data/projects.ts, app/data/projectPricing.ts, app/data/knowledge.ts, beide aanvraag-API’s, app/composables/useSiteAttribution.ts en de statistiekopslag. De strategie no_prefix blijft voor de eerste conversiepatch intact; meertalige indexering is een apart vervolgonderwerp, geen noodzakelijke voorwaarde voor de eerste aanvraag.'),
])

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyX', fontName='Helvetica', fontSize=10, leading=14.2, spaceAfter=9, textColor=colors.HexColor('#26362e')))
styles.add(ParagraphStyle(name='HeadX', fontName='Helvetica-Bold', fontSize=13, leading=17, spaceBefore=8, spaceAfter=7, textColor=colors.HexColor('#173d2a')))
styles.add(ParagraphStyle(name='TitleX', fontName='Helvetica-Bold', fontSize=27, leading=31, spaceAfter=18, textColor=colors.HexColor('#123321')))
styles.add(ParagraphStyle(name='KickX', fontName='Helvetica-Bold', fontSize=9, leading=12, spaceAfter=10, textColor=colors.HexColor('#2c8250')))
styles.add(ParagraphStyle(name='CellX', fontName='Helvetica', fontSize=9, leading=12, textColor=colors.HexColor('#26362e')))
styles.add(ParagraphStyle(name='SmallX', fontName='Helvetica', fontSize=8, leading=10))
W,H = A4
def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#d6dfd8')); c.line(44,42,W-44,42)
    c.setFont('Helvetica',8); c.setFillColor(colors.HexColor('#52675a'))
    c.drawString(44,29,'CPWD / Aanbevelingen voor eerste klanten / 27 november 2026')
    c.drawRightString(W-44,29,str(doc.page))
story=[]
html=[]
for idx,(k,title,blocks) in enumerate(pages):
    if idx: story.append(PageBreak())
    story += [Paragraph(k,styles['KickX']),Paragraph(title,styles['TitleX'])]
    hs=[f'<section><div class="kicker">{k}</div><h1>{escape(title)}</h1>']
    for typ,data in blocks:
        if typ=='table':
            cells=[[Paragraph(escape(x),styles['CellX']) for x in row] for row in data]
            t=Table(cells,colWidths=[141,W-88-141],hAlign='LEFT')
            t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dfede3')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#cfded3'))]))
            story += [t,Spacer(1,10)]
            hs += ['<table>'+''.join('<tr>'+''.join(f'<{"th" if j==0 else "td"}>{escape(x)}</{"th" if j==0 else "td"}>' for x in row)+'</tr>' for j,row in enumerate(data))+'</table>']
        elif typ=='box':
            t=Table([[Paragraph(data,styles['BodyX'])]],colWidths=[W-88]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#edf4ef')),('BOX',(0,0),(-1,-1),.5,colors.HexColor('#cbded0')),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),11),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
            story += [t,Spacer(1,10)]; hs += [f'<aside>{data}</aside>']
        else:
            story.append(Paragraph(data,styles['HeadX' if typ=='h' else 'BodyX']))
            tag='h2' if typ=='h' else 'p'; hs += [f'<{tag}>{data}</{tag}>']
    hs.append('</section>'); html.extend(hs)
doc=SimpleDocTemplate(str(OUT/'cpwd-lead-aanbevelingen.pdf'),pagesize=A4,rightMargin=44,leftMargin=44,topMargin=42,bottomMargin=55,title='CPWD - Van portfolio naar eerste klanten',author='Codex voor CPWD')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
body='\n'.join(html)
import re
body=re.sub(r'<link href="([^"]+)" color="[^"]+">(.*?)</link>',r'<a href="\1">\2</a>',body)
css='''body{font:16px/1.6 system-ui,sans-serif;color:#26362e;background:#eff3ef;margin:0}main{max-width:940px;margin:auto}section{background:white;margin:24px 0;padding:48px;box-shadow:0 2px 15px #193c2110}.kicker{color:#2c8250;font-size:12px;font-weight:700;letter-spacing:.1em}h1{font-size:34px;line-height:1.15;color:#123321}h2{font-size:21px;color:#173d2a}aside{padding:20px;background:#edf4ef;border-left:4px solid #2c8250}table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:12px;text-align:left;vertical-align:top;border-bottom:1px solid #cfded3}th{background:#dfede3}td:first-child{width:26%;font-weight:600}a{color:#237447;overflow-wrap:anywhere}@media(max-width:600px){section{padding:22px}h1{font-size:28px}td,th{padding:8px}}@media print{body{background:white}section{box-shadow:none;break-before:page;margin:0;padding:0}section:first-child{break-before:auto}main{max-width:none}}'''
(OUT/'cpwd-lead-aanbevelingen.html').write_text(f'<!doctype html><html lang="nl"><meta charset="utf-8"><title>CPWD - eerste klanten</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>{css}</style><main>{body}</main></html>')
(OUT/'cpwd-lead-aanbevelingen.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2))
print('Generated PDF and editable HTML report')
