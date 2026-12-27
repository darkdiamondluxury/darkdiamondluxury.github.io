"""Copia _build/letra.css para o fim de assets/page.css e do <style> principal de _build/home.html (entre marcas)."""
import re, os
D = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(D, 'letra.css'), encoding='utf-8').read().strip()
block = '/*LETRA-INI*/\n' + css + '\n/*LETRA-FIM*/'
pat = re.compile(r'/\*LETRA-INI\*/.*?/\*LETRA-FIM\*/', re.S)
p = os.path.join(D, '..', 'assets', 'page.css'); s = open(p, encoding='utf-8').read()
s = pat.sub(lambda m: block, s) if pat.search(s) else s.rstrip() + '\n' + block + '\n'
open(p, 'w', encoding='utf-8').write(s)
p = os.path.join(D, 'home.html'); s = open(p, encoding='utf-8').read()
if pat.search(s): s = pat.sub(lambda m: block, s)
else:
    i = s.index('</style>\n</head>'); s = s[:i] + block + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
