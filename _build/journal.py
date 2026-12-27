"""Journal (D12): guias só em inglês. O texto vive em journal/<ficheiro>.md, cópia exata da nota aprovada no cofre;
aqui só se escolhe o endereço, as fotografias e o aspeto. Regra do Fábio (26/12/2026): só informar, sem prometer nada
nem dizer que é o roteiro que oferecemos; sem botões de reserva na página, só a ligação do fim do texto."""
import html
import os
import re
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
# Fotografias: uma por sítio, vista geral ou panorâmica (Fábio, 26/12/2026). O sítio de cada uma foi confirmado na página da fotografia.
# P: Unsplash (ficheiro, página, autor), "Free to use under the Unsplash License". Servidas pelo Unsplash.
P = {
    'sintra-vila': ('1727530840121-8c4ba4c86ce0', 'PlXeqNR2Tys', 'Alma Haracic'),
    'mouros': ('1792802141318-f020d6567fc2', 'i5kzmyPd5HI', 'Vincent Yap'),
    'roca': ('1646646508929-1d4131712a6a', 'uCLwK784Zvs', 'Anastasiya Dalenka'),
    'lisboa': ('1585334954347-e50fe83cc6ce', 'BWmtnSBbBuk', 'gemmmm'),
    'alfama': ('1501927023255-9063be98970c', 'VHWyqXsWHg0', 'Liam McKay'),
    'comercio': ('1695000089639-cea69840e669', 'MoFg0FWzx_Y', 'Hanvin Cheong'),
    'chiado': ('1582460546225-5f3ed5b59805', 'Z9_s2Zp8_Zw', 'Sandra Grünewald'),
    'ponte': ('1637619294930-6da753c61365', 'Z7BE73trW-c', 'Denis Ismailaj'),
    'lisboa-noite': ('1525207934214-58e69a8f8a3e', 'X87yB-jvYHw', 'Andreas Brücker'),
    'vasco-da-gama': ('1740607815788-d62a356bacf2', 'tLDGaDcc_LY', 'Dmitry Voronov'),
    'obidos': ('1586029714704-d864f4603de0', 'igdMOAseMpg', 'Henrique Ferreira'),
    'nazare': ('1582109256496-a53ee27a51ff', 'wrHatf3xp84', 'Jan vT'),
    'batalha': ('1768064248821-56844c9e18b7', 'FBL--n6wlgw', 'Edson Junior'),
    'coimbra': ('1631053744868-8afbc4df3d4e', 'EAphdmvq6L0', 'Etienne Girardet'),
    'aveiro': ('1720909230544-00469cf830e7', 'VVK6w_W9OGU', 'Margarida Afonso'),
    'porto': ('1570082799531-e8a190b717ca', 'BxniMAJWFAQ', 'Drew Bae'),
    'douro-vinhas': ('1603657289433-e4983d2114b9', '5ZmAyIG_OrI', 'Maksym Kaharlytskyi'),
    'galafura': ('1563819872450-a43b108af96f', 'WE4TA80ntzU', 'Antonio Sessa'),
    'pinhao': ('1768501363698-b8e2af36b2bf', 'qQ7fzbF18M4', 'Steve Matthews'),
    'quinta': ('1638664370752-8188076afbab', '53kK4Wmr4Cs', 'Rach Sam'),
}
# C: Wikimedia Commons (página do ficheiro, autor, licença). Cópias nossas em /assets/journal/, cortadas a 16:9.
# A licença obriga a dizer autor, licença e que foi cortada: sai sozinho nos créditos do rodapé.
C = {
    'pena': ('Palais_national_Pena_Sintra_111.jpg', 'Chabe01', 'by-sa/4.0'),
    'sintra-palacio': ('Palacio_Nacional,_Sintra,_Portugal,_2019-05-25,_DD_78.jpg', 'Diego Delso', 'by-sa/4.0'),
    'regaleira': ('Palácio_da_Regaleira,_Quinta_da_Regaleira_(50657119418).jpg', 'Sonse', 'by/2.0'),
    'monserrate': ('The_beautiful_Palace_of_Monserrate_near_Sintra_(27752301440).jpg', 'travelmag.com', 'by/2.0'),
    'guincho': ('The_Praia_do_Guincho,_Lisbon.jpg', 'Баранов Георгий', 'by-sa/4.0'),
    'castelo-se': ('Lisboa_November_2011-1.jpg', 'Alvesgaspar', 'by-sa/3.0'),
    'belem': ('013832_-_Lisboa_(48086530896).jpg', 'M.Peinado', 'by/2.0'),
    'principe-real': ('16.4.14_Lisbon_57_(13929761434).jpg', 'Donald Judge', 'by/2.0'),
    'sao-pedro': ('Lisboa_al_atardecer_(3937360784).jpg', 'Edgar Jiménez', 'by-sa/2.0'),
    'bairro-alto': ('Lisboa_Bairro_Alto_(53893930842).jpg', 'Jorge Franganillo', 'by/2.0'),
    'alfama-noite': ('Lisbon_Alfama_Night.JPG', 'TeWeBs', 'by-sa/4.0'),
    'alcobaca': ('2026-03-29_Mosteiro_de_Alcobaça_1.jpg', 'Alexkom000', 'by/4.0'),
    'lamego': ('Lamego,_Igreja_de_Nossa_Senhora_dos_Remédios_(6244307442).jpg', 'Arian Zwegers', 'by/2.0'),
}
INDEX = '/journal/'

# hero/fp: fotografia do topo e onde fica o assunto na horizontal (0 a 1), para o corte ao alto no telemóvel.
# figs: título da secção -> [(fotografia, texto alternativo, altura do assunto 0 a 1)]
GUIDES = [
    dict(file='a-day-in-sintra.md', path='/journal/a-day-in-sintra/', dest='d-sintra', label='A day in Sintra',
         title='A day in Sintra from Lisbon: palaces, gardens and the coast',
         desc='The classic Sintra route, from Pena Palace and the old town to Quinta da Regaleira, Monserrate, Cabo da Roca and Cascais.',
         published='2026-12-26', hero='sintra-vila', fp=.5, figs={
             'On the heights: Pena Palace': ('pena', 'Pena Palace on its hilltop, with the plain beyond', .5),
             'Along the ridge: the Moorish Castle': ('mouros', 'The walls of the Moorish Castle above the plain', .5),
             'The old town and the National Palace': ('sintra-palacio', 'The National Palace and the old town of Sintra, seen from above', .5),
             'Quinta da Regaleira': ('regaleira', 'The palace of Quinta da Regaleira and its garden', .5),
             'Monserrate': ('monserrate', 'Monserrate Palace above its lawn', .5),
             'Cabo da Roca': ('roca', 'The lighthouse and cliffs of Cabo da Roca', .5),
             'Guincho and Cascais': ('guincho', 'The dunes and beach of Guincho', .5)}),
    dict(file='a-day-in-lisbon.md', path='/journal/a-day-in-lisbon/', dest='cruise', label='A day in Lisbon',
         title='A day in Lisbon from the cruise terminal: Alfama, Chiado, Belém',
         desc='The classic Lisbon route for a day ashore, from Alfama and the castle to Praça do Comércio, Chiado and Belém by the Tagus.',
         published='2026-12-26', hero='lisboa', fp=.3, figs={
             'Alfama, in the morning': ('alfama', 'The rooftops of Alfama', .45),
             'The castle and the cathedral': ('castelo-se', 'The Castle of São Jorge and Lisbon Cathedral above the rooftops', .5),
             'Praça do Comércio and the Baixa': ('comercio', 'Praça do Comércio, open to the Tagus', .6),
             'Chiado': ('chiado', 'Chiado and the Carmo ruins, seen from the castle', .5),
             'Belém': ('belem', 'The Jerónimos Monastery and its gardens in Belém', .5),
             'The river, late in the day': ('ponte', 'The 25 de Abril Bridge and the statue of Christ the King at dusk', .5)}),
    dict(file='a-first-evening-in-lisbon.md', path='/journal/a-first-evening-in-lisbon/', dest='airport', label='A first evening in Lisbon',
         title='A first evening in Lisbon: viewpoints, dinner and fado',
         desc='How a first evening in Lisbon unfolds, from the garden terraces above the city to dinner in the old quarters and the sound of fado.',
         published='2026-12-26', hero='lisboa-noite', fp=.3, figs={
             'Príncipe Real, before sunset': ('principe-real', 'The old cedar in the garden of Príncipe Real', .5),
             'São Pedro de Alcântara, at dusk': ('sao-pedro', 'The castle seen from the garden of São Pedro de Alcântara at dusk', .5),
             'Dinner in the old quarters': ('bairro-alto', 'An evening street between Bairro Alto and Chiado', .5),
             'Fado, to end the night': ('alfama-noite', 'Alfama at night', .5)}),
    dict(file='lisbon-to-porto-by-road.md', path='/journal/lisbon-to-porto-by-road/', dest='d-porto', label='From Lisbon to Porto: the road north',
         title='Lisbon to Porto by road: Óbidos, Nazaré, Coimbra, Aveiro',
         desc='The classic road from Lisbon to Porto: walled Óbidos, the monasteries of Alcobaça and Batalha, the ocean at Nazaré, Coimbra and Aveiro.',
         published='2026-12-26', hero='vasco-da-gama', fp=.33, figs={
             'Óbidos': ('obidos', 'Óbidos and its castle at sunset', .4),
             'Alcobaça': ('alcobaca', 'The abbey of Alcobaça, seen from above the town', .5),
             'Nazaré': ('nazare', 'The beach and town of Nazaré, seen from the Sítio', .55),
             'Batalha': ('batalha', 'The monastery of Batalha from the air', .5),
             'Coimbra': ('coimbra', 'Coimbra and its university above the river', .65),
             'Aveiro': ('aveiro', 'Moliceiros on the canal in Aveiro', .5),
             'Porto': ('porto', 'Porto, the Douro and the Dom Luís I Bridge', .5)}),
    dict(file='douro-valley-one-day-or-two.md', path='/journal/douro-valley-one-day-or-two/', dest='d-douro', label='The Douro Valley: one day or two?',
         title='The Douro Valley from Lisbon: one day or two?',
         desc='What to see in the Douro Valley, from Lamego and Régua to Pinhão and its terraced vineyards, and why many travellers stay the night.',
         published='2026-12-26', hero='douro-vinhas', fp=.5, figs={
             'Lamego': ('lamego', 'The stairway of Nossa Senhora dos Remédios in Lamego', .5),
             'Régua and the high viewpoints': ('galafura', 'The Douro seen from São Leonardo de Galafura', .5),
             'Pinhão': ('pinhao', 'Pinhão and the hills around it', .5),
             'The quintas': ('quinta', 'A wine estate above the Douro, near Pinhão', .6)}),
]


def src(k):
    return 'https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=2000&q=45' % P[k][0]


def credits(keys):
    """[(ligação, texto, resto em HTML)] sem repetidos; o resto leva a licença quando a fotografia vem do Wikimedia Commons."""
    out = {}
    for k in keys:
        if k in P:
            out['https://unsplash.com/photos/' + P[k][1]] = (P[k][2], '')
        else:
            f, who, lic = C[k]
            out['https://commons.wikimedia.org/wiki/File:' + quote(f)] = (who, f' (Wikimedia Commons, <a href="https://creativecommons.org/licenses/{lic}/">CC {lic.replace("/", " ").upper()}</a>, cropped)')
    return [(u, n, r) for u, (n, r) in out.items()]


def guide_credits(g):
    return credits([g['hero']] + [f[0] for f in g['figs'].values()])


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
.jr .j-fig img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;background:var(--green-3)}
.jr .j-list{list-style:none;padding:0;margin:0;display:grid;gap:clamp(44px,7vh,72px) clamp(24px,3vw,40px)}
@media (min-width:861px){.jr .j-list{grid-template-columns:1fr 1fr}}
@media (min-width:1100px){.jr .j-list{grid-template-columns:repeat(3,minmax(0,1fr))}}
.jr .j-list a{display:block;text-decoration:none}
.jr .j-list img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;background:var(--green-3)}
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
    """Fotografia 16:9; o telemóvel recebe só o tamanho de que precisa."""
    if k in P:
        base = f'https://images.unsplash.com/photo-{P[k][0]}?auto=format&fit=crop&ar=16:9&crop=focalpoint&fp-x=.5&fp-y={y}&q=50'
        one, s = f'{base}&w=828', ', '.join(f'{base}&w={w} {w}w' for w in (400, 640, 828, 1100, 1500))
    else:
        one, s = f'/assets/journal/{k}-1056.webp', ', '.join(f'/assets/journal/{k}-{w}.webp {w}w' for w in (640, 1056))
    return (f'<img src="{one}" srcset="{s}" sizes="{sizes}" width="1280" height="720" alt="{E(alt)}" '
            f'{"" if eager else "loading=" + chr(34) + "lazy" + chr(34) + " "}decoding="async">')


def fig(f):
    return f'<figure class="j-fig">{img(*f, "(min-width:1200px) 1100px, 92vw")}</figure>'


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
