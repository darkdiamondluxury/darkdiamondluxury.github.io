#!/usr/bin/env python3
"""
Gera o site a partir de:
  config.py     dados da empresa, endereços das páginas
  home.html     modelo da página inicial (com marcadores {{...}})
  home_i18n.py  textos da página inicial em PT / EN / ES
  content.py    textos das páginas interiores em PT / EN / ES
Uso:  python3 _build/build.py    (corre a partir da raiz do repositório)
"""
import html
import hashlib as _h, os as _o
CSSV=_h.md5(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'..','assets','page.css'),'rb').read()).hexdigest()[:8]
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from chrome import GOAT, L, SVG_DEFS, dest_name, footer, head, nav, org_ld, page_ld, tel, url  # noqa: E402
from config import BOOKINGS_KEY, BOOKINGS_URL, DESTS, EMAIL, IMG, LANGS, PHONES, PRICE_MODE, PAY_MODE, PAY_URL, REDIRECTS, SITE, SLUGS, WHATSAPP  # noqa: E402
import content  # noqa: E402
from faq import FAQ, FAQ_H  # noqa: E402
from partner import partner_html  # noqa: E402
from prices_page import prices_html  # noqa: E402
import reviews  # noqa: E402
import experiences  # noqa: E402
import journal  # noqa: E402
from prices import lookup_json as prices_lookup, out_names  # noqa: E402
from terms import TERMS, missing as terms_missing  # noqa: E402
from home_i18n import MSG, MSG_FLIGHT, MSG_NOTES, PLACES, T  # noqa: E402

E = html.escape
written = []


def out_path(slug):
    p = slug.strip('/')
    return os.path.join(ROOT, p, 'index.html') if p else os.path.join(ROOT, 'index.html')


def write(slug_or_file, text):
    path = out_path(slug_or_file) if slug_or_file.endswith('/') else os.path.join(ROOT, slug_or_file.lstrip('/'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    written.append(os.path.relpath(path, ROOT))


# ---------------------------------------------------------------- página inicial
def build_home(lang):
    t = T[lang]
    tpl = open(os.path.join(HERE, 'home.html'), encoding='utf-8').read()
    links = (f'<a href="#destinos">{t["nav_dest"]}</a><a href="#servicos">{t["nav_svc"]}</a>'
             f'<a href="#frota">{t["nav_fleet"]}</a><a href="{url("prices", lang)}">{t["nav_prices"]}</a><a href="#parceiros">{t["nav_ag"]}</a>')
    dlinks = f'<span>{L[lang]["dests"]}:</span> ' + ' '.join(f'<a href="{url(d, lang)}">{dest_name(d, lang)}</a>' for d in DESTS)
    js_t = {k: v for k, v in t.items() if k not in ('title', 'desc')}
    rep = {
        '{{LANG}}': lang,
        '{{HEAD}}': head('home', lang, t['title'], t['desc'], org_ld(lang)),
        '{{NAV}}': nav('home', lang, links, '#reservar'),
        '{{FOOTER}}': footer(lang),
        '{{T_JSON}}': json.dumps(js_t, ensure_ascii=False),
        '{{MSG_JSON}}': json.dumps({'tpl': MSG[lang], 'flight': MSG_FLIGHT[lang], 'notes': MSG_NOTES[lang]}, ensure_ascii=False),
        '{{PLACES_JSON}}': json.dumps([[n[lang] if isinstance(n, dict) else n, m] for n, m, _ in PLACES], ensure_ascii=False),
        '{{DLINKS}}': dlinks,
        '{{HERO_PIC}}': pic('https://images.unsplash.com/photo-1765461734605-34657fa04db2?auto=format&fit=crop&w=2200&q=70', 'id="heroImg" alt="" fetchpriority="high" onerror="this.style.display=\'none\'"', fp=.6),
        '{{PIC_LEATHER}}': pic('https://images.unsplash.com/photo-1580929945040-a16adedf9f6a?auto=format&fit=crop&w=2000&q=70', 'alt="" loading="lazy" onerror="this.style.display=\'none\'"'),
        # B12 (14/12): a página não leva preços; só os nomes das tours. O preço vem do servidor no último passo.
        '{{PRICES_JSON}}': json.dumps({'tours': [n for n, _p in prices_lookup(lang)['tours']]}, ensure_ascii=False),
        '{{LX_OUT_JSON}}': json.dumps(out_names()),
        '{{PRICE_MODE}}': PRICE_MODE,
        '{{PRICES_URL}}': url('prices', lang),
        '{{PAY_MODE}}': PAY_MODE, '{{PAY_URL}}': PAY_URL,
        # prazos de cancelamento: um só sítio, TERMS em terms.py
        '{{GRACE_MIN}}': str(TERMS['grace_min']), '{{CANCEL_FREE_H}}': str(TERMS['cancel_free_h']), '{{CANCEL_LONG_H}}': str(TERMS['cancel_long_h']),
        '{{AIRPORT_URL}}': url('airport', lang),
        '{{CRUISE_URL}}': url('cruise', lang),
        '{{CHAUFFEUR_URL}}': url('chauffeur', lang),
        '{{TOURS_URL}}': url('tours', lang),
        '{{EVENTS_URL}}': url('events', lang),
        '{{LONG_URL}}': url('longdistance', lang),
        '{{AG_URL}}': url('agencies', lang),
        '{{JOURNAL_LINE}}': '\n  <p class="h5-jr"><a href="/journal/">Journal <span aria-hidden="true">→</span></a></p>' if lang == 'en' else '',  # os guias só existem em inglês
        '{{WHATSAPP}}': WHATSAPP,
        '{{BK_URL}}': BOOKINGS_URL,
        '{{BK_KEY}}': BOOKINGS_KEY,
        '{{GOAT}}': GOAT,
        '{{EXPERIENCES}}': experiences.band_html(lang, url, lambda u: f'<img src="{_sized(u, 900, 1100)}" srcset="{_sized(u, 420, 520)} 420w, {_sized(u, 900, 1100)} 900w" sizes="(max-width:700px) 38vw, (max-width:860px) 92vw, 30vw" alt="" loading="lazy" decoding="async">', IMG),
        '{{REVIEWS}}': reviews.home_html(lang, BOOKINGS_URL.rsplit('/', 1)[0] + '/', BOOKINGS_KEY),
    }
    for k, v in rep.items():
        tpl = tpl.replace(k, v)

    # Texto "cozido" no HTML de cada língua: o Google lê a página já na língua certa.
    def fill(m):
        key = m.group(3)
        v = t.get(key)
        return m.group(1) + (E(v) if isinstance(v, str) else m.group(4)) + m.group(5)
    tpl = re.sub(r'(<(\w+)\b[^>]*\bdata-i18n="(\w+)"[^>]*>)(.*?)(</\2>)', fill, tpl, flags=re.S)
    tpl = re.sub(r'(data-i18n-ph="(\w+)"\s+placeholder=")[^"]*(")', lambda m: m.group(1) + E(t[m.group(2)]) + m.group(3), tpl)
    assert '{{' not in tpl, re.findall(r'\{\{\w+\}\}', tpl)
    write(url('home', lang), tpl)



# ---------------------------------------------------------------- páginas interiores
PAGE_JS = '''<script>
const nav=document.getElementById('nav');
const solid=()=>nav.classList.toggle('solid', scrollY>40);
addEventListener('scroll',solid,{passive:true}); solid();
document.getElementById('toTop').addEventListener('click',()=>scrollTo({top:0,behavior:'instant'}));
document.getElementById('yr').textContent=new Date().getFullYear();
/* telemóvel: barra de reserva depois do topo; esconde-se quando há outros botões de ação ou o rodapé à vista */
(()=>{const m=document.getElementById('mbar'),hero=document.querySelector('.phero');if(!m||!hero)return;let r=0;
const upd=()=>{r=0;const busy=[...document.querySelectorAll('main .actions,footer')].some(e=>{const x=e.getBoundingClientRect();return x.top<innerHeight-8&&x.bottom>0});
  m.classList.toggle('on',hero.getBoundingClientRect().bottom<innerHeight*.35&&!busy);};
const ask=()=>{if(!r)r=requestAnimationFrame(upd)};addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);ask();})();
</script>'''


def _sized(u, w, h=None):
    """Mesmo ficheiro do Unsplash/Pexels noutro tamanho (h = recorte com essa proporção)."""
    u = re.sub(r'([?&])w=\d+', rf'\g<1>w={w}', u)
    if h:
        u += f'&h={h}' + ('&fit=crop' if 'pexels.com' in u else '')
    return u


def pic(u, attrs='', fp=None):
    """<picture> responsivo: foto vertical no telemóvel ao alto, larguras certas no resto. Imagens locais ficam como estão."""
    if 'unsplash.com' not in u and 'pexels.com' not in u:
        return f'<img src="{u}" {attrs}>'
    focal = f'&crop=focalpoint&fp-x={fp}&fp-y=.5' if fp and 'unsplash.com' in u else ''
    port = ', '.join(f'{_sized(u, w, h)}{focal} {w}w' for w, h in ((600, 1300), (900, 1950)))
    land = ', '.join(f'{_sized(u, w)} {w}w' for w in (800, 1200, 1600, 2200))
    return (f'<picture><source media="(orientation:portrait)" srcset="{port}" sizes="100vw">'
            f'<img src="{_sized(u, 1600)}" srcset="{land}" sizes="100vw" {attrs}></picture>')


def cta_buttons(lang, ctas, ctx):
    l = L[lang]
    out = []
    for i, (kind, label) in enumerate(ctas):
        cls = 'btn' if i == 0 else 'btn ghost'
        if ctx.get('on_gold'):
            cls = 'btn dark' if i == 0 else 'btn ghost'
        if kind == 'book':
            to, svc = ctx.get('to'), ctx.get('svc')
            href = url('home', lang) + (f'?to={to}' if to else f'?svc={svc}' if svc is not None else '') + '#reservar'
        elif kind == 'wa':
            href = f'https://wa.me/{WHATSAPP}' if WHATSAPP else url('home', lang) + '#reservar'
        elif kind == 'mail':
            href = f'mailto:{EMAIL}?subject={E(ctx.get("subject", "Dark Diamond Luxury"))}'
        elif kind == 'tel':
            href = tel(PHONES[0])
        elif kind == 'agencies':
            href = url('agencies', lang)
        else:
            href = kind
        out.append(f'<a class="{cls}" href="{href}">{E(label)}</a>')
    return '<div class="actions">' + ''.join(out) + '</div>'


def block_html(b, lang, ctx):
    k = b['type']
    cls = {'bone': ' bone', 'alt': ' alt'}.get(b.get('bg', ''), '')
    if k == 'split':
        body = ''.join(f'<p>{p}</p>' for p in b.get('p', []))
        if b.get('ticks'):
            body += '<ul class="ticks">' + ''.join(f'<li>{x}</li>' for x in b['ticks']) + '</ul>'
        if b.get('steps'):
            body += '<ol class="steps">' + ''.join(f'<li><div><b>{a}</b>{d}</div></li>' for a, d in b['steps']) + '</ol>'
        if b.get('rows'):
            body += '<dl class="rows">' + ''.join(f'<div><dt>{a}</dt><dd>{d}</dd></div>' for a, d in b['rows']) + '</dl>'
        if b.get('after'):
            body += ''.join(f'<p class="muted">{p}</p>' for p in b['after'])
        if b.get('related') and False:  # 27/12: a lista dos destinos já está no rodapé; no corpo repetia-a
            body += '<div class="related">' + ' '.join(f'<a href="{url(d, lang)}">{dest_name(d, lang)}</a>' for d in b['related']) + '</div>'
        return f'<section class="sec{cls}"><div class="wrap split"><h2 class="display">{b["h"]}</h2><div class="body">{body}</div></div></section>'
    if k == 'cta':
        return (f'<section class="ctab"><div class="wrap"><div><h2 class="display">{b["h"]}</h2>'
                f'{"<p>" + b["p"] + "</p>" if b.get("p") else ""}</div>{cta_buttons(lang, b["ctas"], {**ctx, "on_gold": True})}</div></section>')
    if k == 'faq':
        items = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in b['items'])
        return f'<section class="sec{cls}"><div class="wrap split"><h2 class="display">{b["h"]}</h2><div class="body faq">{items}</div></div></section>'
    if k == 'prices':
        return prices_html(lang, url('home', lang))
    if k == 'reviews':
        return reviews.reviews_html(lang, BOOKINGS_URL.rsplit('/', 1)[0] + '/', BOOKINGS_KEY, E)
    if k == 'prose':
        return f'<section class="sec"><div class="wrap prose">{b["html"]}</div></section>'
    raise ValueError(k)


def build_page(page, lang, d):
    l = L[lang]
    img = d.get('img')
    bg = f'<div class="bg">{pic(IMG[img], chr(97)+"lt=\"\" fetchpriority=\"high\" onerror=\"this.style.display=\'none\'\"")}</div>' if img else ''
    crumbs = f'<p class="crumbs"><a href="{url("home", lang)}">{l["home"]}</a> / {E(d.get("crumb", d["h1"]))}</p>'
    # serviços à medida: a reserva abre já com o serviço escolhido (1 = à disposição, 3 = eventos e casamentos)
    ctx = {'to': d.get('to'), 'subject': d.get('subject'), 'svc': {'chauffeur': 1, 'events': 3}.get(page)}
    hero = (f'<section class="phero{"" if img else " plain"}">{bg}<div class="in">{crumbs}'
            f'<h1 class="display">{d["h1"]}</h1><p class="lead">{d["lead"]}</p>'
            f'{cta_buttons(lang, [("#parceria", c[1]) if page == "agencies" and c[0] == "mail" else c for c in d.get("ctas", [])], ctx) if d.get("ctas") else ""}</div></section>')
    bl = list(d.get('blocks', []))
    faq = FAQ.get(page, {}).get(lang)
    if faq:
        at = len(bl) - 1 if bl and bl[-1]['type'] == 'cta' else len(bl)
        bl.insert(at, dict(type='faq', h=FAQ_H[lang], items=faq))
    tail = ''
    if page == 'agencies' and bl and bl[-1]['type'] == 'cta':
        bl.pop()  # o pedido de parceria substitui o bloco final
        tail = partner_html(lang, WHATSAPP, EMAIL, E)
    blocks = ''.join(block_html(b, lang, ctx) for b in bl) + tail
    if page in experiences.EXP:  # D14: experiência logo a seguir ao topo; o resto da página fica igual
        blocks = experiences.section_html(page, lang, url('home', lang), url) + blocks
    # D22: no telemóvel, a reserva fica sempre à mão nas páginas de destino e de serviço (não nos guias nem nas páginas legais)
    mbar = ''
    if d.get('ctas') and d['ctas'][0][0] == 'book' and (page.startswith('d-') or page in ('airport', 'cruise', 'chauffeur', 'tours', 'events', 'longdistance')):
        bh = re.search(r'href="([^"]+)"', cta_buttons(lang, d['ctas'][:1], ctx)).group(1)
        bl_ = d['ctas'][0][1] if page in ('chauffeur', 'events') else l['book']
        mbar = f'<div class="mbar" id="mbar"><a class="btn" href="{bh}">{E(bl_)}</a><a class="btn wa" href="https://wa.me/{WHATSAPP}" rel="noopener">WhatsApp</a></div>'
    t = T[lang]
    h = url('home', lang)
    links = (f'<a href="{h}#destinos">{t["nav_dest"]}</a><a href="{h}#servicos">{t["nav_svc"]}</a>'
             f'<a href="{h}#frota">{t["nav_fleet"]}</a>'
             f'<a href="{url("prices", lang)}"{" aria-current=" + chr(34) + "page" + chr(34) if page == "prices" else ""}>{t["nav_prices"]}</a>'
             f'<a href="{url("agencies", lang)}"{" aria-current=" + chr(34) + "page" + chr(34) if page == "agencies" else ""}>{t["nav_ag"]}</a>')
    ld = page_ld(page, lang, d, ' '.join(re.sub('<[^>]+>', ' ', d.get('crumb', d['h1'])).split()), url('home', lang), url(page, lang), faq)
    doc = f'''<!doctype html>
<html lang="{lang}">
<head>
{head(page, lang, d['title'], d['desc'], ld, _sized(IMG[img], 1200, 630) if img and IMG[img].startswith('http') else None)}
<link rel="preload" href="/assets/cinzel-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/page.css?v={CSSV}">
</head>
<body class="pg-{page}{' gp' if page in ('agencies','airport','cruise','chauffeur','tours','events','longdistance') or page.startswith('d-') else ''}">
{SVG_DEFS}
{nav(page, lang, links, url('home', lang) + '#reservar')}
<main>
{hero}
{blocks}
</main>
{mbar}
{footer(lang)}
{PAGE_JS}
{GOAT}
</body>
</html>
'''
    if page == 'terms' and TERMS['live'] and terms_missing():
        raise SystemExit(f'Termos: faltam decisões antes de publicar: {terms_missing()}')
    if page == 'terms' and not TERMS['live']:
        doc = doc.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
    write(url(page, lang), doc)


def journal_page(path, title, desc, h1, body, crumbs, credits, top='', og=None, extra=None, plain=False):
    """D12: página do Journal, só em inglês. Topo igual ao do resto do site, com o botão de reservar (27/12); no texto não há botões."""
    lang, t, h = 'en', T['en'], url('home', 'en')
    links = (f'<a href="{h}#destinos">{t["nav_dest"]}</a><a href="{h}#servicos">{t["nav_svc"]}</a><a href="{h}#frota">{t["nav_fleet"]}</a>'
             f'<a href="{url("prices", lang)}">{t["nav_prices"]}</a><a href="{url("agencies", lang)}">{t["nav_ag"]}</a>')
    bar = nav('home', lang, links, h + '#reservar', only=True)
    ld = page_ld('journal', lang, {}, h1, h, path)
    if path != journal.INDEX:
        items = ld['@graph'][0]['itemListElement']
        items[-1]['position'] = 3
        items.insert(1, {'@type': 'ListItem', 'position': 2, 'name': 'Journal', 'item': SITE + journal.INDEX})
    if extra:
        ld['@graph'].append(extra)
    write(path, f'''<!doctype html>
<html lang="{lang}">
<head>
{head('journal', lang, title, desc, ld, og, path=path)}
<link rel="preload" href="/assets/cinzel-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/page.css?v={CSSV}">
{journal.CSS}
</head>
<body class="pg-journal gp jr">
{SVG_DEFS}
{bar}
<main>
<section class="phero{' plain' if plain else ''}">{top}<div class="in"><p class="crumbs"><a href="{h}">{L[lang]['home']}</a> / {crumbs}</p><h1 class="display">{E(h1)}</h1></div></section>
{body}
</main>
{footer(lang, credits)}
{PAGE_JS}
{GOAT}
</body>
</html>
''')


def build_journal(g):
    h1, body = journal.body(g)
    hero = journal.src(g['hero'])
    og = _sized(hero, 1200, 630)
    org = {'@id': SITE + '/#org', '@type': 'Organization', 'name': 'Dark Diamond Luxury', 'url': SITE + '/'}
    art = {'@type': 'Article', 'headline': h1, 'description': g['desc'], 'image': og, 'inLanguage': 'en', 'url': SITE + g['path'],
           'author': org, 'publisher': org, 'datePublished': g['published']}
    bg = pic(hero, 'alt="" fetchpriority="high" onerror="this.style.display=\'none\'"', fp=g['fp'])
    journal_page(g['path'], g['title'], g['desc'], h1, body, f'<a href="{journal.INDEX}">Journal</a>', journal.guide_credits(g),
                 top=f'<div class="bg">{bg}</div>', og=og, extra=art)


def build_journal_index():
    journal_page(journal.INDEX, 'Journal · Dark Diamond Luxury', 'Guides to Sintra, Lisbon, the road to Porto and the Douro Valley.', 'Journal',
                 journal.index_body(), 'Journal', journal.credits([g['hero'] for g in journal.GUIDES]),
                 og=_sized(journal.src(journal.GUIDES[0]['hero']), 1200, 630), plain=True)


def build_redirects():
    for old, new in REDIRECTS.items():
        write(old, f'<!doctype html><html lang="pt"><head><meta charset="utf-8"><title>Dark Diamond Luxury</title>'
                   f'<meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{SITE}{new}">'
                   f'<script>location.replace("{new}")</script></head><body><a href="{new}">{SITE}{new}</a></body></html>')


def build_sitemap():
    rows = []
    for page in SLUGS:
        if (page == 'terms' and not TERMS['live']) or page in ('reviews', 'support'):  # suporte da app: é para a equipa; a página fica, fora do mapa
            continue
        for lang in LANGS:
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{url(page, l)}"/>' for l in LANGS)
            pri = '1.0' if page == 'home' else '0.4' if page in ('privacy', 'legal', 'support', 'terms') else '0.8'
            rows.append(f'  <url><loc>{SITE}{url(page, lang)}</loc>{alts}<priority>{pri}</priority></url>')
    for p in [journal.INDEX] + [g['path'] for g in journal.GUIDES]:  # só em inglês: sem hreflang
        rows.append(f'  <url><loc>{SITE}{p}</loc><priority>0.6</priority></url>')
    write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')
    write('/robots.txt', f'# O site público pode ser indexado; a app interna (/Despacho/) e o gerador (/_build/) não.\n'
          f'User-agent: *\nDisallow: /Despacho/\nDisallow: /_build/\n\nSitemap: {SITE}/sitemap.xml\n')


def build_cname():
    """Domínio próprio: o GitHub Pages lê o ficheiro CNAME na raiz.
    Enquanto SITE for o endereço *.github.io, não pode existir CNAME (o site deixava de abrir)."""
    import os
    from urllib.parse import urlparse
    host = urlparse(SITE).hostname or ''
    path = os.path.join(ROOT, 'CNAME')
    if host.endswith('github.io'):
        if os.path.exists(path): os.remove(path)
    else:
        with open(path, 'w', encoding='utf-8') as f: f.write(host + '\n')

NF = {'en': ('Page not found.', 'The address may have changed. You can book from here or go back to the home page.', 'Home page'),
      'pt': ('Página não encontrada.', 'O endereço pode ter mudado. Pode reservar a partir daqui ou voltar à página inicial.', 'Página inicial'),
      'es': ('Página no encontrada.', 'Puede que la dirección haya cambiado. Puede reservar desde aquí o volver a la página de inicio.', 'Página de inicio'),
      'fr': ('Page introuvable.', "L'adresse a peut-être changé. Vous pouvez réserver d'ici ou revenir à la page d'accueil.", "Page d'accueil")}


def build_404():
    """Página 404 de todo o domínio, com o menu, o botão de reservar e o rodapé. Aparece na língua do endereço (/pt/, /es/, /fr/; senão inglês).
    Endereços da app interna (/Despacho/app/...) voltam à entrada da app, porque a app trata da navegação sozinha."""
    out = ''
    for lang in LANGS:
        t, h = T[lang], url('home', lang)
        links = (f'<a href="{h}#destinos">{t["nav_dest"]}</a><a href="{h}#servicos">{t["nav_svc"]}</a><a href="{h}#frota">{t["nav_fleet"]}</a>'
                 f'<a href="{url("prices", lang)}">{t["nav_prices"]}</a><a href="{url("agencies", lang)}">{t["nav_ag"]}</a>')
        h1, p, back = NF[lang]
        out += (f'<div class="nf" data-l="{lang}" lang="{lang}"{"" if lang == "en" else " hidden"}>{nav("home", lang, links, h + "#reservar")}'
                f'<main><section class="phero plain"><div class="in"><h1 class="display">{E(h1)}</h1><p class="lead">{E(p)}</p>'
                f'<div class="actions"><a class="btn" href="{h}#reservar">{L[lang]["book"]}</a><a class="btn ghost" href="{h}">{E(back)}</a></div></div></section></main>{footer(lang)}</div>')
    write('/404.html', f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Page not found · Dark Diamond Luxury</title><meta name="robots" content="noindex"><meta name="theme-color" content="#050505">
<script>if(location.pathname.indexOf('/Despacho/app')===0){{location.replace('/Despacho/app/');}}</script>
<link rel="icon" href="/assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="stylesheet" href="/assets/page.css?v={CSSV}"></head><body>
{out}
<script>(function(){{var m=/^\\/(pt|es|fr)(\\/|$)/.exec(location.pathname),l=m?m[1]:'en';document.documentElement.lang=l;
document.querySelectorAll('.nf').forEach(function(d){{if(d.getAttribute('data-l')===l)d.hidden=false;else d.remove();}});}})();</script>
{PAGE_JS}
</body></html>
''')


if __name__ == '__main__':
    for lang in LANGS:
        build_home(lang)
        for page, data in content.PAGES.items():
            build_page(page, lang, data[lang])
    for g in journal.GUIDES:
        build_journal(g)
    build_journal_index()
    build_redirects()
    build_404()
    build_sitemap()
    build_cname()
    # tabela para a função de pagamento (o servidor recalcula sempre o preço)
    import prices as _P
    _j = _P.lookup_json('pt')
    _j['cap'] = _P.CAPACITY; _j['carNames'] = _P.VEH_NAME; _j['extra15'] = _P.EXTRA_15MIN
    with open(os.path.join(HERE, 'functions', 'prices.json'), 'w', encoding='utf-8') as _f:
        json.dump(_j, _f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(written)} ficheiros gerados')
