"""Journal (D12): guias só em inglês. O texto vive em journal/<ficheiro>.md, cópia exata da nota aprovada no cofre;
aqui só se escolhe o endereço, as fotografias e o aspeto. Regra do Fábio (26/12/2026): só informar, sem prometer nada
nem dizer que é o roteiro que oferecemos; sem botões de reserva na página, só a ligação do fim do texto."""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
U = 'https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=2000&q=70'

GUIDES = [dict(
    file='a-day-in-sintra.md', path='/journal/a-day-in-sintra/', dest='d-sintra',
    title='A day in Sintra from Lisbon: palaces, gardens and the coast',
    desc='The classic Sintra route, from Pena Palace and the old town to Quinta da Regaleira, Monserrate, Cabo da Roca and Cascais.',
    published='2026-12-26',
    hero=U % '1753112982199-d2a448263224', fp=.76,
    # fotografia que abre cada secção: título da secção -> (endereço, texto alternativo)
    figs={
        'Quinta da Regaleira': (U % '1696535203558-47e6461fbd8e', 'The Initiation Well at Quinta da Regaleira, seen from above'),
        'Monserrate': (U % '1580504734863-5f2ef3fc987e', 'Monserrate Palace and its garden'),
        'Cabo da Roca': (U % '1646646508929-1d4131712a6a', 'The lighthouse and cliffs of Cabo da Roca'),
    },
    credits=[('https://unsplash.com/photos/a-colorful-castle-stands-against-a-deep-blue-sky-ddSrouAtBZo', 'Andres Oropeza'),
             ('https://unsplash.com/photos/a-spiral-staircase-in-a-stone-building-with-moss-growing-on-the-sides-ChNFgs0mYEI', 'Andrey Masiero'),
             ('https://unsplash.com/photos/brown-and-white-concrete-building-zi8uMnnKY5s', 'Dulcineia Dias'),
             ('https://unsplash.com/photos/uCLwK784Zvs', 'Anastasiya Dalenka')],
)]

CSS = '''<style>
.jr .phero::after{background:linear-gradient(180deg,rgba(5,5,5,.5) 0%,rgba(5,5,5,.1) 32%,rgba(5,5,5,.62) 66%,rgba(5,5,5,.94) 100%)}
.jr .phero .crumbs,.jr .phero .crumbs a{color:var(--ink)!important}
.jr .phero h1{max-width:18ch}
.jr .j-in{display:grid;gap:clamp(56px,9vh,96px)}
.jr .j-lead{max-width:62ch;font-size:clamp(1.08rem,1rem + .4vw,1.3rem)}
.jr .j-lead p+p{margin-top:18px}
.jr .split h2{position:static}
.jr .split p{max-width:62ch;line-height:1.7}
.jr .j-fig{margin:0 0 clamp(28px,4vw,48px)}
.jr .j-fig img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;background:var(--green-3)}
@media (min-width:861px){.jr .j-fig img{aspect-ratio:16/9}}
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


def fig(u, alt, sized):
    s = ', '.join(f'{sized(u, w)} {w}w' for w in (600, 900, 1200, 1600, 2200))
    return (f'<figure class="j-fig"><img src="{sized(u, 1200)}" srcset="{s}" sizes="(min-width:1200px) 1100px, 92vw" '
            f'width="1200" height="800" alt="{E(alt)}" loading="lazy" decoding="async"></figure>')


def body(g, sized):
    h1, intro, secs = load(g)
    out = f'<div class="j-lead">{"".join(map(inline, intro))}</div>'
    for h, ps in secs:
        f = fig(*g['figs'][h], sized) if h in g['figs'] else ''
        out += f'<div>{f}<div class="split"><h2 class="display">{E(h)}</h2><div class="body">{"".join(map(inline, ps))}</div></div></div>'
    return h1, f'<article class="sec"><div class="wrap j-in">{out}</div></article>'


def sintra_line():
    """Linha discreta na página de destino em inglês, a seguir a "Worth seeing"."""
    return {g['dest']: f'From the Journal: <a href="{g["path"]}">{E(load(g)[0].split(":")[0])}</a>' for g in GUIDES}
