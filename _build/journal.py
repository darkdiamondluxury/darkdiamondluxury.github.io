"""Journal (D12): guias só em inglês. O texto vive em journal/<ficheiro>.md, cópia exata da nota aprovada no cofre;
aqui só se escolhe o endereço, as fotografias e o aspeto. Regra do Fábio (26/12/2026): só informar, sem prometer nada
nem dizer que é o roteiro que oferecemos; sem botões de reserva na página, só a ligação do fim do texto."""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
# Fotografias: chave -> (ficheiro no Unsplash, página da fotografia, autor). Todas "Free to use under the Unsplash License".
# O sítio de cada uma foi confirmado a 26/12/2026 pela página da fotografia e à vista.
P = {
    'pena-torres': ('1753112982199-d2a448263224', 'ddSrouAtBZo', 'Andres Oropeza'),
    'pena': ('1697394494123-c6c1323a14f7', 'a-castle-like-building-with-a-yellow-roof-LhYFlcgQQJA', 'Hasmik Ghazaryan Olson'),
    'mouros': ('1639995779567-ab147cfc9a8d', 'rm-rnNlagxo', 'Dominik Dancs'),
    'sintra-palacio': ('1726508513828-ccecbba710ff', 'Bz6mw5lyUqM', 'Cesare Gramatica'),
    'sintra-vila': ('1727530840121-8c4ba4c86ce0', 'PlXeqNR2Tys', 'Alma Haracic'),
    'regaleira': ('1696535203558-47e6461fbd8e', 'ChNFgs0mYEI', 'Andrey Masiero'),
    'monserrate': ('1580504734863-5f2ef3fc987e', 'zi8uMnnKY5s', 'Dulcineia Dias'),
    'roca': ('1646646508929-1d4131712a6a', 'uCLwK784Zvs', 'Anastasiya Dalenka'),
    'guincho': ('1600790867491-b3ac27ec9406', '7i80KH8HtwI', 'Afonso Azevedo Neves'),
    'cascais': ('1587973878097-ef3aabd5eeaa', '1V-hH2oF3ls', 'Calin Stan'),
    'alfama-rio': ('1653580978823-2f087049fa04', 'xmVC-K5U268', 'Lisha Riabinina'),
    'alfama': ('1605641532626-5ab1dab56350', 'mR_AxcbVivg', 'Veronika Martinelli'),
    'castelo': ('1731049326707-fd355ea1ae8b', 'OEg5LzUlnew', 'Desiree M'),
    'se': ('1592861921989-48098261df8c', '7YU15hXa5FI', 'Mark Lawson'),
    'comercio': ('1583917328190-49b66e91bc67', 'm3pLCoIgYoc', 'Reiseuhu'),
    'brasileira': ('1779092292700-c0117a5ddfae', 'tMoR4eDIUmc', 'Leah Leong'),
    'jeronimos': ('1680126800710-255188bbd1ac', 'Po4ba7Zuifs', 'José Francisco García Cuenca'),
    'ponte': ('1637619294930-6da753c61365', 'Z7BE73trW-c', 'Denis Ismailaj'),
    'lisboa-noite': ('1525207934214-58e69a8f8a3e', 'X87yB-jvYHw', 'Andreas Brücker'),
    'principe-real': ('1550759876-3971cbd6f42d', 'bmCIfdTASLE', 'Martin Kallur'),
    'mesa': ('1575373162495-a9390f1905e0', 'RnEAH_39UBA', 'Theodor Vasile'),
    'fado': ('1773489425897-56d20c17d923', '7uRg_I-knuo', 'Edgar'),
    'obidos-poente': ('1586029714704-d864f4603de0', 'igdMOAseMpg', 'Henrique Ferreira'),
    'obidos': ('1697394491967-c6faf458ced7', 'zrS1BMZjvyM', 'Hasmik Ghazaryan Olson'),
    'alcobaca': ('1630078167061-3afaf6fed300', 'SYUD3b7TvmQ', 'Francisco Surrador'),
    'nazare': ('1677618031630-768ddc4f4fad', '9QvAt30RLoE', 'Slava Jamm'),
    'batalha': ('1602382782696-8017c93f6d98', 'G4DwlLR3ubI', 'Maria da Saudade Paiva'),
    'coimbra': ('1697992251532-3e3b197b4722', 'uQFnfKPbbd4', 'Miriam Pereira'),
    'aveiro': ('1562564875-478697867200', 'mgdH55YI9Lg', 'Ricardo Resende'),
    'porto': ('1725126147246-167960b69c25', 'qeRlAGk6R5Y', 'Filipe Nobre'),
    'douro-vinhas': ('1603657289433-e4983d2114b9', '5ZmAyIG_OrI', 'Maksym Kaharlytskyi'),
    'lamego': ('1708896676159-6549b0accbfc', 'BQyglGNaUdM', 'Marcelo Santos'),
    'galafura': ('1563819872450-a43b108af96f', 'WE4TA80ntzU', 'Antonio Sessa'),
    'pinhao': ('1768501363555-85f477d5420d', 'NYqTuh8f1Zw', 'Steve Matthews'),
    'quinta': ('1638664370752-8188076afbab', '53kK4Wmr4Cs', 'Rach Sam'),
}
INDEX = '/journal/'

# hero/fp: fotografia do topo e onde fica o assunto na horizontal (0 a 1), para o corte ao alto no telemóvel.
# figs: título da secção -> [(fotografia, texto alternativo, altura do assunto 0 a 1)]
GUIDES = [
    dict(file='a-day-in-sintra.md', path='/journal/a-day-in-sintra/', dest='d-sintra', label='A day in Sintra',
         title='A day in Sintra from Lisbon: palaces, gardens and the coast',
         desc='The classic Sintra route, from Pena Palace and the old town to Quinta da Regaleira, Monserrate, Cabo da Roca and Cascais.',
         published='2026-12-26', hero='pena-torres', fp=.76, figs={
             'On the heights: Pena Palace': [('pena', 'Pena Palace above the hills of Sintra', .5)],
             'Along the ridge: the Moorish Castle': [('mouros', 'The walls and towers of the Moorish Castle', .55)],
             'The old town and the National Palace': [('sintra-palacio', 'The National Palace of Sintra', .5), ('sintra-vila', 'The old town of Sintra', .5)],
             'Quinta da Regaleira': [('regaleira', 'The Initiation Well at Quinta da Regaleira, seen from above', .5)],
             'Monserrate': [('monserrate', 'Monserrate Palace and its garden', .5)],
             'Cabo da Roca': [('roca', 'The lighthouse and cliffs of Cabo da Roca', .5)],
             'Guincho and Cascais': [('guincho', 'The dunes of Guincho late in the day', .5), ('cascais', 'The bay of Cascais', .5)]}),
    dict(file='a-day-in-lisbon.md', path='/journal/a-day-in-lisbon/', dest='cruise', label='A day in Lisbon',
         title='A day in Lisbon from the cruise terminal: Alfama, Chiado, Belém',
         desc='The classic Lisbon route for a day ashore, from Alfama and the castle to Praça do Comércio, Chiado and Belém by the Tagus.',
         published='2026-12-26', hero='alfama-rio', fp=.72, figs={
             'Alfama, in the morning': [('alfama', 'Morning light over the rooftops of Alfama', .45)],
             'The castle and the cathedral': [('castelo', 'The Castle of São Jorge', .5), ('se', 'Lisbon Cathedral', .45)],
             'Praça do Comércio and the Baixa': [('comercio', 'Praça do Comércio and its triumphal arch', .5)],
             'Chiado': [('brasileira', 'The entrance of the café A Brasileira, in Chiado', .5)],
             'Belém': [('jeronimos', 'The Jerónimos Monastery', .5)],
             'The river, late in the day': [('ponte', 'The 25 de Abril Bridge and the statue of Christ the King at dusk', .5)]}),
    dict(file='a-first-evening-in-lisbon.md', path='/journal/a-first-evening-in-lisbon/', dest='airport', label='A first evening in Lisbon',
         title='A first evening in Lisbon: viewpoints, dinner and fado',
         desc='How a first evening in Lisbon unfolds, from the garden terraces above the city to dinner in the old quarters and the sound of fado.',
         published='2026-12-26', hero='lisboa-noite', fp=.3, figs={
             'Príncipe Real, before sunset': [('principe-real', 'A tram passing the mansions of Príncipe Real', .6)],
             # São Pedro de Alcântara: sem fotografia confirmada (26/12/2026)
             'Dinner in the old quarters': [('mesa', 'A table by the window, above the rooftops of Lisbon', .7)],
             'Fado, to end the night': [('fado', 'The sign of a fado house in Lisbon', .6)]}),
    dict(file='lisbon-to-porto-by-road.md', path='/journal/lisbon-to-porto-by-road/', dest='d-porto', label='From Lisbon to Porto: the road north',
         title='Lisbon to Porto by road: Óbidos, Nazaré, Coimbra, Aveiro',
         desc='The classic road from Lisbon to Porto: walled Óbidos, the monasteries of Alcobaça and Batalha, the ocean at Nazaré, Coimbra and Aveiro.',
         published='2026-12-26', hero='obidos-poente', fp=.45, figs={
             'Óbidos': [('obidos', 'A street in Óbidos', .5)],
             'Alcobaça': [('alcobaca', 'The façade of the abbey of Alcobaça', .45)],
             'Nazaré': [('nazare', 'The promontory of Nazaré', .5)],
             'Batalha': [('batalha', 'The monastery of Batalha', .5)],
             'Coimbra': [('coimbra', 'The old university palace in Coimbra', .5)],
             'Aveiro': [('aveiro', 'A moliceiro on the canal in Aveiro', .5)],
             'Porto': [('porto', 'Ribeira and the Dom Luís I Bridge in Porto', .5)]}),
    dict(file='douro-valley-one-day-or-two.md', path='/journal/douro-valley-one-day-or-two/', dest='d-douro', label='The Douro Valley: one day or two?',
         title='The Douro Valley from Lisbon: one day or two?',
         desc='What to see in the Douro Valley, from Lamego and Régua to Pinhão and its terraced vineyards, and why many travellers stay the night.',
         published='2026-12-26', hero='douro-vinhas', fp=.5, figs={
             'Lamego': [('lamego', 'The sanctuary of Nossa Senhora dos Remédios in Lamego', .65)],
             'Régua and the high viewpoints': [('galafura', 'The Douro seen from São Leonardo de Galafura', .5)],
             'Pinhão': [('pinhao', 'Pinhão, seen from above', .5)],
             'The quintas': [('quinta', 'A wine estate above the Douro, near Pinhão', .5)]}),
]


def src(k):
    return 'https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=2000&q=45' % P[k][0]


def credits(keys):
    seen = dict((P[k][1], P[k][2]) for k in keys)
    return [('https://unsplash.com/photos/' + p, n) for p, n in seen.items()]


def guide_credits(g):
    return credits([g['hero']] + [k for f in g['figs'].values() for k, _a, _y in f])


CSS = '''<style>
.jr .phero::after{background:linear-gradient(180deg,rgba(5,5,5,.5) 0%,rgba(5,5,5,.1) 32%,rgba(5,5,5,.62) 66%,rgba(5,5,5,.94) 100%)}
.jr .phero .crumbs,.jr .phero .crumbs a{color:var(--ink)!important}
.jr .phero h1{max-width:20ch}
.jr .phero.plain{min-height:38svh}
.jr .j-in{display:grid;gap:clamp(56px,9vh,96px)}
.jr .j-lead{max-width:62ch;font-size:clamp(1.08rem,1rem + .4vw,1.3rem)}
.jr .j-lead p+p{margin-top:18px}
.jr .split h2{position:static}
.jr .split p{max-width:62ch;line-height:1.7}
.jr .j-fig{margin:0 0 clamp(28px,4vw,48px)}
.jr .j-fig img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:var(--green-3)}
@media (min-width:861px){.jr .j-fig img{aspect-ratio:16/9}}
.jr .j-two{display:grid;gap:12px}
@media (min-width:861px){.jr .j-two{grid-template-columns:1fr 1fr}.jr .j-two img{aspect-ratio:3/2}}
.jr .j-list{list-style:none;padding:0;margin:0;display:grid;gap:clamp(44px,7vh,72px) clamp(24px,3vw,40px)}
@media (min-width:861px){.jr .j-list{grid-template-columns:1fr 1fr}}
.jr .j-list a{display:block;text-decoration:none}
.jr .j-list img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:var(--green-3)}
.jr .j-list h2{font-size:clamp(1.35rem,2.1vw,1.8rem);line-height:1.2;color:var(--gold);margin:20px 0 8px;text-wrap:balance}
.jr .j-list p{max-width:56ch;line-height:1.6}
@media (hover:hover){.jr .j-list a:hover h2{text-decoration:underline;text-decoration-thickness:.05em}}
.jr .j-end a{display:inline-flex;align-items:center;min-height:44px;color:var(--gold)}
</style>'''


def load(g):
    """Devolve (h1, introdução, [(h2, [parágrafos])])."""
    parts = [p.strip() for p in open(os.path.join(HERE, 'journal', g['file']), encoding='utf-8').read().split('\n\n') if p.strip()]
    h1, intro, secs = parts[0][2:], [], []
    for p in parts[1:]:
        if p.startswith('## '):
            secs.append((p[3:], []))
        else:
            (secs[-1][1] if secs else intro).append(p)
    missing = set(g['figs']) - {h for h, _ in secs}
    assert not missing, missing
    return h1, intro, secs


def inline(p):
    p = re.sub(r'\*(.+?)\*', r'<em lang="pt">\1</em>', E(p, quote=False))
    link = re.fullmatch(r'\[(.+?)\]\(https://darkdiamondluxury\.pt(/.*?)\)', p)
    return f'<p class="j-end"><a href="{link[2]}">{link[1]}</a></p>' if link else f'<p>{p}</p>'


def img(k, alt, y, sizes, eager=False):
    """Fotografia 3:2 já cortada no servidor de imagens; o telemóvel recebe só o tamanho de que precisa."""
    base = f'https://images.unsplash.com/photo-{P[k][0]}?auto=format&fit=crop&ar=3:2&crop=focalpoint&fp-x=.5&fp-y={y}&q=50'
    s = ', '.join(f'{base}&w={w} {w}w' for w in (400, 640, 828, 1100, 1500))
    return (f'<img src="{base}&w=828" srcset="{s}" sizes="{sizes}" width="1200" height="800" alt="{E(alt)}" '
            f'{"" if eager else "loading=" + chr(34) + "lazy" + chr(34) + " "}decoding="async">')


def fig(items):
    two = len(items) > 1
    sizes = '(min-width:1200px) 545px, (min-width:861px) 45vw, 92vw' if two else '(min-width:1200px) 1100px, 92vw'
    return f'<figure class="j-fig{" j-two" if two else ""}">' + ''.join(img(k, a, y, sizes) for k, a, y in items) + '</figure>'


def body(g):
    h1, intro, secs = load(g)
    out = f'<div class="j-lead">{"".join(map(inline, intro))}</div>'
    for h, ps in secs:
        f = fig(g['figs'][h]) if h in g['figs'] else ''
        out += f'<div>{f}<div class="split"><h2 class="display">{E(h)}</h2><div class="body">{"".join(map(inline, ps))}</div></div></div>'
    return h1, f'<article class="sec"><div class="wrap j-in">{out}</div></article>'


def index_body():
    li = ''.join(f'<li><a href="{g["path"]}">{img(g["hero"], "", .5, "(min-width:1200px) 530px, (min-width:861px) 45vw, 92vw", n < 1)}'
                 f'<h2>{E(load(g)[0])}</h2><p>{E(g["desc"])}</p></a></li>' for n, g in enumerate(GUIDES))
    return f'<section class="sec"><div class="wrap"><ul class="j-list">{li}</ul></div></section>'


def dest_lines():
    """Linha discreta na página de destino em inglês, a levar ao seu guia."""
    return {g['dest']: f'From the Journal: <a href="{g["path"]}">{E(g["label"])}</a>' for g in GUIDES}
