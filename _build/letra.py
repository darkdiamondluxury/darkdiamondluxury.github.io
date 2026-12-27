"""Copia os blocos de CSS partilhados (_build/letra.css e _build/movel.css) para o fim de assets/page.css e do <style> principal de _build/home.html, entre marcas."""
import re, os
D = os.path.dirname(os.path.abspath(__file__))
for tag, src in (('LETRA', 'letra.css'), ('MOVEL', 'movel.css'), ('AJUSTES', 'ajustes.css')):
    css = open(os.path.join(D, src), encoding='utf-8').read().strip()
    block = f'/*{tag}-INI*/\n' + css + f'\n/*{tag}-FIM*/'
    pat = re.compile(rf'/\*{tag}-INI\*/.*?/\*{tag}-FIM\*/', re.S)
    p = os.path.join(D, '..', 'assets', 'page.css'); s = open(p, encoding='utf-8').read()
    s = pat.sub(lambda m: block, s) if pat.search(s) else s.rstrip() + '\n' + block + '\n'
    open(p, 'w', encoding='utf-8').write(s)
    p = os.path.join(D, 'home.html'); s = open(p, encoding='utf-8').read()
    if pat.search(s): s = pat.sub(lambda m: block, s)
    else:
        i = s.index('</style>\n</head>'); s = s[:i] + block + '\n' + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
