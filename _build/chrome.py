# Peças comuns a todas as páginas: <head>, navegação, troca de língua e rodapé.
import html
import json
import re

from config import (BRAND, COVERAGE, DESTS, EMAIL, INSTAGRAM, SAME_AS, LANG_NAME, LANGS, LEGAL, LOCALE, PHONES, SITE, SLUGS,
                    WHATSAPP, WHATSAPP_ALL)
from journal import INDEX as JOURNAL_INDEX  # noqa: E402
from terms import TERMS as _TERMS  # noqa: E402
TERMS_LIVE = _TERMS['live']

E = html.escape

L = {
 'pt': dict(nav_label='Principal', menu='Menu', lang_label='Língua', contact='Contacto', company='Empresa', info='Informação', services='Serviços',
            airport='Transfer aeroporto', cruise='Terminal de cruzeiros', chauffeur='Motorista à disposição', tours='Tours privados', events='Eventos e casamentos', longd='Longa distância', agencies='Agências e parceiros', dests='Destinos',
            privacy='Privacidade', legal='Informação legal', support='Suporte da app', complaints='Livro de Reclamações',
            top='Voltar ao início', book='Reservar', rnaat='Registo RNAAT n.º', nipc='NIPC', brand_of='é uma marca de',
            terms='Termos e condições', credits_btn='Créditos das fotografias', credits='Fotografias ilustrativas, Unsplash License:', home='Início', coverage='Cobertura'),
 'en': dict(nav_label='Main', menu='Menu', lang_label='Language', contact='Contact', company='Company', info='Information', services='Services',
            airport='Airport transfer', cruise='Cruise terminal', chauffeur='Chauffeur at disposal', tours='Private tours', events='Events and weddings', longd='Long distance', agencies='Agencies and partners', dests='Destinations',
            privacy='Privacy', legal='Legal information', support='App support', complaints='Complaints Book (Livro de Reclamações)',
            top='Back to top', book='Book', rnaat='RNAAT registration no.', nipc='VAT no. (NIPC)', brand_of='is a brand of',
            terms='Terms and conditions', credits_btn='Photo credits', credits='Illustrative photographs, Unsplash License:', home='Home', coverage='Coverage'),
 'fr': dict(nav_label='Principal', menu='Menu', lang_label='Langue', contact='Contact', company='Entreprise', info='Informations', services='Services',
            airport='Transfert aéroport', cruise='Terminal de croisières', chauffeur='Chauffeur à disposition', tours='Tours privés', events='Événements et mariages', longd='Longue distance', agencies='Agences et partenaires', dests='Destinations',
            privacy='Confidentialité', legal='Mentions légales', support="Assistance de l'app", complaints='Livre de réclamations (Livro de Reclamações)',
            top='Retour en haut', book='Réserver', rnaat='Enregistrement RNAAT nº', nipc='NIF (NIPC)', brand_of='est une marque de',
            terms='Conditions générales', credits_btn='Crédits des photographies', credits='Photographies illustratives, Unsplash License :', home='Accueil', coverage='Zone couverte'),
 'es': dict(nav_label='Principal', menu='Menú', lang_label='Idioma', contact='Contacto', company='Empresa', info='Información', services='Servicios',
            airport='Traslado aeropuerto', cruise='Terminal de cruceros', chauffeur='Chófer a disposición', tours='Tours privados', events='Eventos y bodas', longd='Larga distancia', agencies='Agencias y partners', dests='Destinos',
            privacy='Privacidad', legal='Aviso legal', support='Soporte de la app', complaints='Libro de Reclamaciones (Livro de Reclamações)',
            top='Volver arriba', book='Reservar', rnaat='Registro RNAAT n.º', nipc='NIF (NIPC)', brand_of='es una marca de',
            terms='Términos y condiciones', credits_btn='Créditos de las fotografías', credits='Fotografías ilustrativas, Unsplash License:', home='Inicio', coverage='Cobertura'),
}
DEST_NAME = {'d-sintra': 'Sintra', 'd-cascais': 'Cascais', 'd-comporta': 'Comporta', 'd-evora': 'Évora', 'd-fatima': 'Fátima',
             'd-algarve': 'Algarve', 'd-porto': {'pt': 'Porto', 'en': 'Porto', 'es': 'Oporto', 'fr': 'Porto'},
             'd-madrid': 'Madrid', 'd-sevilla': {'pt': 'Sevilha', 'en': 'Seville', 'es': 'Sevilla', 'fr': 'Séville'}, 'd-marbella': 'Marbella',
             'd-arrabida': 'Arrábida', 'd-obidos': {'pt': 'Óbidos e Nazaré', 'en': 'Óbidos and Nazaré', 'es': 'Óbidos y Nazaré', 'fr': 'Óbidos et Nazaré'},
             'd-douro': {'pt': 'Vale do Douro', 'en': 'Douro Valley', 'es': 'Valle del Duero', 'fr': 'Vallée du Douro'}}


def dest_name(k, lang):
    n = DEST_NAME[k]
    return n[lang] if isinstance(n, dict) else n


def url(page, lang):
    return SLUGS[page][lang]


def head(page, lang, title, desc, extra_ld=None, og_image=None, path=None):
    """<meta>, canonical, hreflang (versões noutras línguas) e Open Graph. path = página numa só língua (Journal): sem hreflang."""
    alts = ''
    if not path:
        alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(page, l)}">' for l in LANGS)
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{url(page, LANGS[0])}">'
    here = path or url(page, lang)
    ld = ''
    if extra_ld:
        ld = f'<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>'
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#050505">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="canonical" href="{SITE}{here}">
{alts}
<link rel="icon" href="/assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="{"article" if path else "website"}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{here}">
<meta property="og:image" content="{E(og_image) if og_image else SITE + "/assets/og.png"}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-site-verification" content="7xoDgQRwv990JpySxhvBizAM3TBYI5-SQdsn1q0e9Ig">
{ld}'''


# Zona servida: Lisboa e região, destinos com página própria e os três países (sem preços).
AREA_SERVED = ([{'@type': 'City', 'name': 'Lisboa'}, {'@type': 'AdministrativeArea', 'name': 'Área Metropolitana de Lisboa'}]
               + [{'@type': 'Place', 'name': n} for n in ('Sintra', 'Cascais', 'Arrábida', 'Óbidos', 'Nazaré', 'Comporta', 'Évora', 'Fátima',
                                                           'Algarve', 'Porto', 'Vale do Douro', 'Madrid', 'Sevilla', 'Marbella')]
               + [{'@type': 'Country', 'name': n} for n in ('Portugal', 'Spain', 'France')])
# Tipos de serviço (nome por língua + tipo em inglês, que é o que os motores leem melhor).
SERVICES_LD = [
    ('Airport transfer', {'pt': 'Transfer do aeroporto', 'en': 'Airport transfer', 'es': 'Traslado aeropuerto', 'fr': 'Transfert aéroport'}),
    ('Cruise port transfer', {'pt': 'Transfer do terminal de cruzeiros', 'en': 'Cruise port transfer', 'es': 'Traslado terminal de cruceros', 'fr': 'Transfert terminal de croisière'}),
    ('Chauffeur at disposal', {'pt': 'Motorista à disposição', 'en': 'Chauffeur at your disposal', 'es': 'Chófer a disposición', 'fr': 'Chauffeur à disposition'}),
    ('Private tours', {'pt': 'Tours privados', 'en': 'Private tours', 'es': 'Tours privados', 'fr': 'Tours privés'}),
    ('Event and wedding transportation', {'pt': 'Eventos e casamentos', 'en': 'Events and weddings', 'es': 'Eventos y bodas', 'fr': 'Événements et mariages'}),
    ('Long-distance transfer', {'pt': 'Transfers de longa distância', 'en': 'Long-distance transfers', 'es': 'Traslados de larga distancia', 'fr': 'Transferts longue distance'}),
]
SERVICE_TYPE = dict(zip(('airport', 'cruise', 'chauffeur', 'tours', 'events', 'longdistance'), (s[0] for s in SERVICES_LD)))
# Frota (lotação da tabela da CM, como no site).
FLEET_TXT = {'pt': 'Frota Mercedes-Benz: Classe E e Classe S (até 3 passageiros), Classe V (6), Vito (8), Sprinter (15) e minibus (21).',
             'en': 'Mercedes-Benz fleet: E-Class and S-Class (up to 3 passengers), V-Class (6), Vito (8), Sprinter (15) and minibus (21).',
             'es': 'Flota Mercedes-Benz: Clase E y Clase S (hasta 3 pasajeros), Clase V (6), Vito (8), Sprinter (15) y minibús (21).',
             'fr': 'Flotte Mercedes-Benz : Classe E et Classe S (jusqu’à 3 passagers), Classe V (6), Vito (8), Sprinter (15) et minibus (21).'}


def org_ld(lang):
    """Dados estruturados para o Google e as IAs (quem somos, onde, contactos, horário, serviços, frota). Sem preços."""
    every_day = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    return {
        '@context': 'https://schema.org', '@type': 'LocalBusiness', '@id': SITE + '/#org', 'name': BRAND, 'legalName': LEGAL['name'],
        'url': SITE + '/', 'image': SITE + '/assets/og.png', 'logo': SITE + '/assets/icon-512.png',
        'telephone': PHONES[0], 'email': EMAIL, 'vatID': 'PT' + LEGAL['nipc'],
        'address': {'@type': 'PostalAddress', 'streetAddress': LEGAL['street'], 'postalCode': LEGAL['postcode'],
                    'addressLocality': LEGAL['city'], 'addressCountry': 'PT'},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': every_day, 'opens': '00:00', 'closes': '23:59'}],
        'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'reservations', 'telephone': p, 'email': EMAIL,
                          'availableLanguage': ['Portuguese', 'English', 'Spanish', 'French'],
                          'hoursAvailable': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': every_day, 'opens': '00:00', 'closes': '23:59'}} for p in PHONES],
        'knowsLanguage': ['pt', 'en', 'es', 'fr'],
        'sameAs': list(SAME_AS),
        'areaServed': AREA_SERVED,
        'currenciesAccepted': 'EUR',
        'paymentAccepted': 'Credit card, Debit card, Apple Pay, Google Pay, MB WAY',
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': {'pt': 'Serviços', 'en': 'Services', 'es': 'Servicios', 'fr': 'Services'}[lang],
                            'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': names[lang], 'serviceType': st}}
                                                for st, names in SERVICES_LD]},
        # Frota só em texto, na description (18/12/2026): 'Vehicle' é um tipo de Product para o Google, que então exige preço ou avaliações
        # e dava erro no Search Console (Fragmentos de produto). Preços não entram (D9, B12).
        'description': {'pt': 'Transfers privados, tours e motorista à disposição em Lisboa, Portugal, Espanha e França.',
                        'en': 'Private transfers, tours and chauffeur services in Lisbon, Portugal, Spain and France.',
                        'es': 'Traslados privados, tours y chófer a disposición en Lisboa, Portugal, España y Francia.',
                        'fr': 'Transferts privés, tours et chauffeur à disposition à Lisbonne, au Portugal, en Espagne et en France.'}[lang] + ' ' + FLEET_TXT[lang],
    }


SERVICE_PAGES = ('airport', 'cruise', 'chauffeur', 'tours', 'events', 'longdistance')


def page_ld(page, lang, d, crumb_name, home_url, page_url, faq=None):
    """Migalhas + serviço, para o Google perceber a página."""
    graph = [{'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': BRAND, 'item': SITE + home_url},
        {'@type': 'ListItem', 'position': 2, 'name': crumb_name, 'item': SITE + page_url}]}]
    if page == 'agencies':
        org = org_ld(lang); org.pop('@context'); graph.append(org)
    if page in SERVICE_PAGES or page.startswith('d-'):
        graph.append({'@type': 'Service', 'name': ' '.join(re.sub('<[^>]+>', ' ', d['h1']).split()).rstrip('.'), 'description': d['desc'], 'url': SITE + page_url,
                      'serviceType': SERVICE_TYPE.get(page, 'Private transfer'), 'category': 'Chauffeur service', 'inLanguage': lang,
                      'provider': {'@type': 'LocalBusiness', '@id': SITE + '/#org', 'name': BRAND, 'telephone': PHONES[0], 'url': SITE + '/', 'sameAs': list(SAME_AS)},
                      'areaServed': AREA_SERVED,
                      'availableChannel': {'@type': 'ServiceChannel', 'serviceUrl': SITE + page_url, 'servicePhone': {'@type': 'ContactPoint', 'telephone': PHONES[0]},
                                           'availableLanguage': ['Portuguese', 'English', 'Spanish', 'French']},
                      'hoursAvailable': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
                                         'opens': '00:00', 'closes': '23:59'}})
    if faq:
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
    return {'@context': 'https://schema.org', '@graph': graph}


def lang_switch(page, lang, only=None):
    """only = página que só existe nesta língua (Journal): mostra só essa, sem ligação para outras páginas."""
    l = L[lang]
    if only:
        return f'<div class="lang"><a aria-current="true" lang="{lang}">{LANG_NAME[lang]}</a></div>'
    cur = ' aria-current="true"'
    items = ''.join(
        f'<a href="{url(page, x)}" hreflang="{x}" lang="{x}"{cur if x == lang else ""}>{LANG_NAME[x]}</a>'
        for x in ['pt', 'en', 'es', 'fr'])
    return f'<nav class="lang" aria-label="{l["lang_label"]}">{items}</nav>'


def nav(page, lang, links_html, cta_href, only=None):
    l = L[lang]
    return f'''<header class="nav" id="nav">
  <a class="brand" href="{url('home', lang)}" aria-label="{BRAND}"><img src="/assets/logo-96.webp" alt="" width="40" height="40"><span class="dk">Dark</span> <span class="dm">Diamond</span> <span class="lux">Luxury</span></a>
  <nav class="links" aria-label="{l['nav_label']}">{links_html}</nav>
  {lang_switch(page, lang, only)}
  <details class="menu" onclick="if(event.target.closest('a'))this.removeAttribute('open')"><summary aria-label="{l['menu']}"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></summary><nav aria-label="{l['menu']}">{links_html}<a class="mbook" href="{cta_href}">{l['book']}</a><span class="mcall"><a href="{tel(PHONES[0])}">{PHONES[0]}</a><a href="https://wa.me/{PHONES[0].replace('+', '').replace(' ', '')}" rel="noopener">WhatsApp</a></span></nav></details>
  <a class="btn" href="{cta_href}">{l['book']}</a>
</header>'''


SVG_DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="dd" viewBox="0 0 24 24"><path d="M6 3h12l4 6-10 12L2 9z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M2 9h20M9 3l3 18 3-18" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round" opacity=".7"/></symbol>
</svg>'''


def tel(p):
    return 'tel:' + p.replace(' ', '')


def footer(lang, credits=()):
    """credits = autores das fotografias que só esta página usa: [(ligação, nome)]."""
    l = L[lang]
    more = ''.join(f',\n    <a href="{u}">{n}</a>{r}' for u, n, r in credits)
    jr = f'<a href="{JOURNAL_INDEX}">Journal</a>' if lang == 'en' else ''  # D12: só no rodapé em inglês
    wa = ''
    ig = f'<a href="{INSTAGRAM}">Instagram</a>' if INSTAGRAM else ''
    phones = ''.join(
        f'<span class="ph"><a href="{tel(p)}">{p}</a>'
        + (f' · <a href="https://wa.me/{p.replace("+", "").replace(" ", "")}">WhatsApp</a>' if p.replace('+', '').replace(' ', '') in WHATSAPP_ALL else '')
        + '</span>' for p in PHONES)
    dests = ' '.join(f'<a href="{url(d, lang)}">{dest_name(d, lang)}</a>' for d in DESTS)  # espaços = pontos onde a linha pode quebrar
    return f'''<footer>
  <div class="foot-top">
    <div class="word"><img src="/assets/logo-320.webp" alt="" width="200" height="200" loading="lazy"><span class="dk">Dark</span> <span class="dm">Diamond</span><br><em>Luxury</em></div>
    <button class="btn totop" type="button" id="toTop"><span>{l['top']}</span><span aria-hidden="true">↑</span></button>
  </div>
  <div class="cols">
    <div><b>{l['contact']}</b>{phones}<a href="mailto:{EMAIL}">{EMAIL}</a>{wa}{ig}
      <p class="cov"><b>{l['coverage']}</b>{COVERAGE[lang]}</p></div>
    <div><details class="fold" open><summary>{l['services']}</summary><a href="{url('airport', lang)}">{l['airport']}</a><a href="{url('chauffeur', lang)}">{l['chauffeur']}</a><a href="{url('tours', lang)}">{l['tours']}</a><a href="{url('events', lang)}">{l['events']}</a><a href="{url('longdistance', lang)}">{l['longd']}</a><a href="{url('cruise', lang)}">{l['cruise']}</a></details>
      <details class="fold sub" open><summary>{l['dests']}</summary><span class="inline">{dests}</span></details></div>
    <div><details class="fold" open><summary>{l['info']}</summary>{jr}<a href="{url('agencies', lang)}">{l['agencies']}</a><a href="{url('legal', lang)}">{l['legal']}</a>{f'<a href="{url("terms", lang)}">{l["terms"]}</a>' if TERMS_LIVE else ''}<a href="{url('privacy', lang)}">{l['privacy']}</a><a href="{url('privacy', lang)}#cookies" data-ddl-cookies>Cookies</a><a href="https://www.livroreclamacoes.pt" rel="noopener">{l['complaints']}</a></details></div>
  </div>
  <script>if(matchMedia('(max-width:700px)').matches)document.querySelectorAll('footer details.fold,details.dc-g').forEach(function(d){{d.open=false}})</script>
  <p class="legalline">{BRAND} {l['brand_of']} {LEGAL['name']} · {l['nipc']} {LEGAL['nipc']} · {LEGAL['street']}, {LEGAL['postcode']} {LEGAL['city']} · {l['rnaat']} {LEGAL['rnaat']}</p>
  <details class="credits"><summary>{l['credits_btn']}</summary>
    <p><span>{'Illustrative photographs. Unsplash License, unless another licence is shown:' if any(r for _u, _n, r in credits) else l['credits']}</span>
    <a href="https://unsplash.com/photos/jHw55im3a8Q">Marc Najera</a>,
    <a href="https://unsplash.com/photos/JlnS8Zl9RcQ">Dani and Juan</a>,
    <a href="https://unsplash.com/photos/yydI2Op7ILs">Iler Stoe</a>,
    <a href="https://unsplash.com/photos/oe4QHK9EwS8">Luis Quintero</a>,
    <a href="https://unsplash.com/photos/a-castle-like-building-with-a-yellow-roof-LhYFlcgQQJA">Hasmik Ghazaryan Olson</a>,
    <a href="https://unsplash.com/photos/yellow-tram-in-historic-lisbon-street-ljhCEaHYWJ8">Aayush Gupta</a>,
    <a href="https://unsplash.com/photos/white-and-blue-boat-on-sea-near-white-concrete-building-during-daytime-1V-hH2oF3ls">Calin Stan</a>,
    <a href="https://unsplash.com/photos/a-group-of-stone-pillars-sitting-next-to-each-other-PP2SUFjOoCE">Beatriz Queiroz</a>,
    <a href="https://unsplash.com/photos/metropolis-building-and-gran-via-madrid-WBGjg0DsO_g">Florian Wehde</a>,
    <a href="https://unsplash.com/photos/plaza-de-espana-architecture-in-seville-a96wj8idE_I">Tânia Mousinho</a>,
    <a href="https://unsplash.com/photos/a-view-of-a-golf-course-with-the-ocean-in-the-background-Alo3lgdV2CU">Frederik Rosar</a>,
    <a href="https://www.pexels.com/photo/aerial-view-of-fatima-sanctuary-in-portugal-30443719/">magr S (Pexels)</a>,
    <a href="https://www.pexels.com/photo/sunny-praia-da-rocha-beach-in-algarve-portugal-33887497/">Carel Voorhorst (Pexels)</a>,
    <a href="https://unsplash.com/photos/c1iZp1LoIpM">Pascal Bernardon</a>,
    <a href="https://www.pexels.com/photo/aerial-view-of-luxury-marina-in-marbella-spain-28428861/">David Pickup (Pexels)</a>,
    <a href="https://unsplash.com/photos/interior-view-of-a-cars-steering-wheel-and-dashboard-Oqq4isWzHsU">William G</a>,
    <a href="https://unsplash.com/photos/couple-walks-towards-a-mediterranean-style-building-XL09jDIzg3Y">Fotógrafo Samuel Cruz</a>,
    <a href="https://unsplash.com/photos/a-scenic-view-of-a-valley-with-a-river-running-through-it-n0IVV6m5hfI">Thomas Gabernig</a>,
    <a href="https://unsplash.com/photos/a-historic-castle-stands-above-a-charming-town--fSVBga4c6k">João Rodrigues</a>,
    <a href="https://unsplash.com/photos/green-trees-near-body-of-water-during-daytime-Rl26Fyw6BtY">Francisco Barrento</a>,
    <a href="https://unsplash.com/photos/white-cruise-ship-on-sea-during-daytime-xEJoSsDCnR8">Georgy Trofimov</a>{more}.
  </details>
  <p class="copy">© <span id="yr">2026</span> {BRAND}.</p>
</footer>'''

GOAT = """<script data-goatcounter="https://darkdiamondluxury.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
<script>
/* Telemóvel ou tablet? (21/12/2026) Antes só se olhava para o tipo de ponteiro, e browsers dentro de apps (ex.: app do Claude
   no iPhone) diziam "rato". Agora juntam-se vários sinais: o próprio browser, o nome do aparelho, o iPad que se faz passar
   por Mac (Mac com ecrã tátil) e ecrã tátil + ecrã pequeno. Um portátil tátil (ecrã grande) continua a ser computador. */
window.ddlIsMobile=function(){try{var n=navigator,ua=n.userAgent||'',tp=n.maxTouchPoints||0;
 if(n.userAgentData&&n.userAgentData.mobile===true)return true;
 if(/iPhone|iPad|iPod|Android|Mobile|Silk|Kindle|BlackBerry|Opera Mini|IEMobile/i.test(ua))return true;
 if(/Macintosh/.test(ua)&&tp>1)return true;
 var touch=tp>0||('ontouchstart' in window),small=Math.min(screen.width||0,screen.height||0)<=820;
 if(touch&&small)return true;
 return matchMedia('(pointer:coarse)').matches&&!matchMedia('(any-pointer:fine)').matches&&Math.min(screen.width||0,screen.height||0)<=900}catch(e){return false}};
/* Medição de comportamento (GoatCounter, sem cookies). Cada evento leva a página de onde veio. */
window.gcEv=function(p,t){try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:p,title:t||location.pathname,event:true})}catch(e){}};
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'',ev=null;
 if(h.indexOf('tel:')===0)ev='contacto-telefone';else if(h.indexOf('wa.me')>-1)ev='contacto-whatsapp';else if(h.indexOf('mailto:')===0)ev='contacto-email';
 else if(a.closest('.lang'))ev='lingua-'+(a.getAttribute('hreflang')||'');else if(h.indexOf('#reservar')>-1)ev='botao-reservar';
 if(ev)gcEv(ev,location.pathname)},true);
document.addEventListener('toggle',function(e){var d=e.target;if(d.matches&&d.matches('.faq details')&&d.open){var q=d.querySelector('summary');gcEv('faq/'+(q?q.textContent.trim():''),location.pathname)}},true);
/* Avisos ao escritório (app): uma visita = um aviso; a reserva a meio também avisa. Sem cookies: só um número aleatório desta visita,
   guardado no separador (sessionStorage). A cidade é calculada no servidor e o IP não é guardado. ?equipa=1 desliga neste aparelho. */
(function(){var U='https://ccwzqtdxugutkgdupgxc.supabase.co/functions/v1/site-sinal';window.ddlSinal=function(){};try{
 var q=new URLSearchParams(location.search);if(q.get('equipa')==='1')localStorage.setItem('ddl_equipa','1');if(q.get('equipa')==='0')localStorage.removeItem('ddl_equipa');
 if(localStorage.getItem('ddl_equipa')||navigator.webdriver||!/darkdiamondluxury[.]pt$/.test(location.hostname))return;
 var send=function(b){try{fetch(U,{method:'POST',keepalive:true,headers:{'content-type':'text/plain'},body:JSON.stringify(b)})}catch(e){}};
 var sid=sessionStorage.getItem('ddl_sid');
 if(!sid){sid=(window.crypto&&crypto.randomUUID)?crypto.randomUUID():(Math.random().toString(36).slice(2)+Date.now().toString(36));sessionStorage.setItem('ddl_sid',sid);
  send({ev:'visita',sid:sid,lang:document.documentElement.lang,path:location.pathname,title:/^[/](pt[/]|es[/]|fr[/])?$/.test(location.pathname)?'Página inicial':(document.title.split(/ [|·–—] /).filter(function(x){return !/Dark Diamond/.test(x)})[0]||document.title),ref:document.referrer,utm:q.get('utm_source')||'',utm_source:q.get('utm_source')||'',utm_medium:q.get('utm_medium')||'',utm_campaign:q.get('utm_campaign')||'',
   tz:(Intl.DateTimeFormat().resolvedOptions().timeZone||''),mobile:window.ddlIsMobile()});}
 else send({ev:'pagina',sid:sid});
 window.ddlSinal=function(b){b.sid=sid;send(b)};
 /* D21: pessoa ou robô. Um gesto verdadeiro (toque, tecla, roda, rato a mexer) ou 10 s com a página à vista marcam a visita como de uma pessoa.
    Só diz que houve sinal, não qual gesto. Uma vez por visita; espera 1,5 s para a visita já estar registada. */
 if(!sessionStorage.getItem('ddl_h')){var t0=Date.now(),hd=0,hv=0,hi,G=['pointerdown','touchstart','keydown','wheel','mousemove'],
  hu=function(k){if(hd)return;hd=1;clearInterval(hi);G.forEach(function(n){removeEventListener(n,hg,true)});try{sessionStorage.setItem('ddl_h','1')}catch(e){}
   setTimeout(function(){send({ev:'pessoa',sid:sid,por:k})},Math.max(0,1500-(Date.now()-t0)))},
  mx=null,hg=function(e){if(!e||e.isTrusted===false)return;
   if(e.type==='mousemove'){var c=e.clientX+','+e.clientY;if(mx===null||mx===c){mx=c;return}} /* um só movimento parado (robôs dão um em 0,0) não conta */
   hu('gesto')};
  G.forEach(function(n){addEventListener(n,hg,{capture:true,passive:true})});
  hi=setInterval(function(){if(document.visibilityState==='visible'&&++hv>=10)hu('tempo')},1000);}
}catch(e){}})();
</script>"""

# D17 (21/12/2026): aviso de cookies, eventos próprios, PostHog com consentimento e "O que faltou?" (tracking.py)
from tracking import data_block  # noqa: E402
GOAT = GOAT + data_block()
