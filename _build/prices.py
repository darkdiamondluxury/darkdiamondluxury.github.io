# Tabela de preços do site (versão de 14/12/2026: tudo -10 % a pedido do Bruno, B12; documento do Projeto "claude/tabela-precos-site.md").
# Regra da descida (Fábio, 14/12): todos os valores finais de 25/11 × 0,9, arredondados ao euro (pontes e ferry incluídos).
# Valores em euros, IVA incluído, preço final para o cliente. Transfers só ida, a partir do aeroporto ou de Lisboa.
# Para mudar um preço: alterar aqui e voltar a gerar o site. Nada mais no código tem valores.

# Viaturas públicas, por ordem de preço. Código usado no formulário de reserva.
VEH = [('E', 'Classe E'), ('V', 'Classe V'), ('T', 'Vito'), ('S', 'Classe S'), ('P', 'Sprinter'), ('M', 'Minibus')]
VEH_NAME = {
    'pt': ['Classe E', 'Classe V', 'Vito', 'Classe S', 'Sprinter', 'Minibus'],
    'en': ['E-Class', 'V-Class', 'Vito', 'S-Class', 'Sprinter', 'Minibus'],
    'es': ['Clase E', 'Clase V', 'Vito', 'Clase S', 'Sprinter', 'Minibús'],
    'fr': ['Classe E', 'Classe V', 'Vito', 'Classe S', 'Sprinter', 'Minibus'],
}

def _n(pt, en=None, es=None, fr=None):
    return {'pt': pt, 'en': en or pt, 'es': es or pt, 'fr': fr or pt}

# Grupos de destinos: (nome, [(nome do destino, km, [E, V, Vito, S, Sprinter, Minibus]), ...])
TRANSFERS = [
    (_n('Lisboa', 'Lisbon', 'Lisboa', 'Lisbonne'), [
        (_n('Lisboa (aeroporto ↔ cidade)', 'Lisbon (airport ↔ city)', 'Lisboa (aeropuerto ↔ ciudad)', 'Lisbonne (aéroport ↔ ville)'), 15, [44, 62, 71, 80, 116, 143]),
    ]),
    (_n('Linha de Cascais e Sintra', 'Cascais coast and Sintra', 'Costa de Cascais y Sintra', 'Côte de Cascais et Sintra'), [
        (_n('Oeiras'), 23, [50, 68, 77, 87, 123, 151]),
        (_n('Taguspark'), 23, [50, 68, 77, 87, 123, 151]),
        (_n('Carcavelos'), 27, [50, 68, 77, 87, 123, 151]),
        (_n('Estoril'), 31, [53, 72, 81, 92, 129, 157]),
        (_n('Sintra'), 29, [53, 72, 81, 92, 129, 157]),
        (_n('Cascais'), 36, [59, 77, 87, 99, 136, 165]),
        (_n('Guincho'), 39, [62, 82, 92, 104, 141, 170]),
    ]),
    (_n('Margem Sul', 'South of the Tagus', 'Sur del Tajo', 'Rive sud du Tage'), [
        (_n('Costa da Caparica'), 22, [51, 69, 79, 89, 128, 156]),
        (_n('Aroeira'), 27, [55, 74, 83, 94, 133, 161]),
        (_n('Alcochete'), 29, [56, 75, 84, 95, 136, 164]),
        (_n('Sesimbra'), 44, [86, 106, 119, 134, 174, 205]),
        (_n('Palmela'), 46, [87, 109, 121, 136, 176, 208]),
        (_n('Setúbal'), 49, [89, 111, 123, 139, 179, 211]),
        (_n('Tróia por barco ¹', 'Tróia by ferry ¹', 'Tróia en ferry ¹', 'Tróia en ferry ¹'), 49, [160, 197, 221, 225, 342, 405]),
        (_n('Tróia por Alcácer', 'Tróia via Alcácer', 'Tróia por Alcácer', 'Tróia via Alcácer'), 137, [266, 300, 326, 367, 428, 477]),
        (_n('Comporta'), 118, [230, 261, 284, 321, 375, 421]),
    ]),
    (_n('Oeste', 'West coast', 'Oeste', 'Ouest'), [
        (_n('Mafra'), 35, [80, 101, 113, 127, 167, 197]),
        (_n('Ericeira'), 46, [86, 106, 119, 134, 174, 205]),
        (_n('Torres Vedras'), 46, [86, 106, 119, 134, 174, 205]),
        (_n('Santa Cruz'), 61, [98, 121, 133, 150, 192, 224]),
        (_n('Óbidos'), 80, [161, 188, 205, 232, 280, 319]),
        (_n("Praia d'El Rey"), 93, [185, 213, 232, 263, 312, 354]),
        (_n('Peniche'), 97, [192, 221, 241, 272, 323, 365]),
    ]),
    (_n('Centro', 'Centre', 'Centro', 'Centre'), [
        (_n('Nazaré'), 118, [230, 261, 284, 321, 375, 421]),
        (_n('Alcobaça'), 118, [230, 261, 284, 321, 375, 421]),
        (_n('Fátima'), 120, [233, 266, 288, 326, 381, 427]),
        (_n('Tomar'), 130, [251, 284, 310, 349, 406, 454]),
        (_n('Leiria'), 139, [267, 302, 328, 370, 428, 478]),
        (_n('Figueira da Foz'), 193, [365, 407, 439, 497, 564, 624]),
        (_n('Coimbra'), 199, [375, 419, 452, 510, 580, 640]),
        (_n('Buçaco', 'Buçaco', 'Buçaco', 'Buçaco'), 225, [422, 468, 506, 572, 645, 710]),
    ]),
    (_n('Alentejo'), [
        (_n('Évora'), 133, [257, 291, 315, 356, 413, 462]),
        (_n('Sines'), 158, [302, 338, 367, 415, 476, 529]),
        (_n('Beja'), 175, [332, 372, 402, 455, 519, 575]),
    ]),
    (_n('Algarve'), [
        (_n('Albufeira'), 254, [474, 525, 566, 639, 718, 788]),
        (_n('Vilamoura'), 262, [489, 540, 582, 658, 739, 810]),
        (_n('Faro'), 275, [512, 565, 609, 689, 771, 845]),
        (_n('Lagos'), 294, [546, 602, 649, 733, 819, 896]),
    ]),
    (_n('Norte e interior', 'North and inland', 'Norte e interior', 'Nord et intérieur'), [
        (_n('Covilhã'), 272, [507, 560, 603, 681, 764, 837]),
        (_n('Viseu'), 284, [528, 582, 628, 709, 794, 869]),
        (_n('Porto'), 306, [563, 620, 669, 755, 843, 923]),
        (_n('Régua / Douro', 'Régua / Douro Valley', 'Régua / Valle del Duero', 'Régua / Vallée du Douro'), 350, [611, 671, 724, 817, 910, 994]),
    ]),
    (_n('Espanha', 'Spain', 'España', 'Espagne'), [
        (_n('Badajoz'), 224, [420, 466, 504, 569, 643, 707]),
        (_n('Sevilha', 'Seville', 'Sevilla', 'Séville'), 461, [731, 800, 861, 973, 1077, 1174]),
        (_n('Madrid'), 627, [910, 994, 1067, 1206, 1328, 1443]),
        (_n('Marbella'), 712, [1002, 1092, 1173, 1326, 1457, 1580]),
    ]),
]

# Tours tabeladas. None = sob orçamento (o botão leva ao pedido de orçamento).
TOURS = [
    (_n('Lisboa — 4 h', 'Lisbon — 4 h', 'Lisboa — 4 h', 'Lisbonne — 4 h'), [144, 162, 180, 252, 270, 288]),
    (_n('Lisboa — 8 h', 'Lisbon — 8 h', 'Lisboa — 8 h', 'Lisbonne — 8 h'), [252, 284, 315, 441, 473, 504]),
    (_n('Lisboa à noite — 3 h', 'Lisbon by night — 3 h', 'Lisboa de noche — 3 h', 'Lisbonne de nuit — 3 h'), [154, 167, 181, 235, 248, 262]),
    (_n('Sintra e Cascais — 4 h', 'Sintra and Cascais — 4 h', 'Sintra y Cascais — 4 h', 'Sintra et Cascais — 4 h'), [167, 199, 222, 288, 338, 381]),
    (_n('Queluz, Sintra, Cascais e Estoril — 8 h', 'Queluz, Sintra, Cascais and Estoril — 8 h', 'Queluz, Sintra, Cascais y Estoril — 8 h', 'Queluz, Sintra, Cascais et Estoril — 8 h'), [284, 330, 368, 493, 558, 615]),
    (_n('Estoril e Cascais à noite — 3h30', 'Estoril and Cascais by night — 3h30', 'Estoril y Cascais de noche — 3h30', 'Estoril et Cascais de nuit — 3h30'), [194, 224, 246, 302, 351, 391]),
    (_n('Sesimbra, Arrábida e Setúbal — 8 h', 'Sesimbra, Arrábida and Setúbal — 8 h', 'Sesimbra, Arrábida y Setúbal — 8 h', 'Sesimbra, Arrábida et Setúbal — 8 h'), [301, 348, 388, 509, 576, 634]),
    (_n('Fátima — 4 h de visita', 'Fátima — 4 h visit', 'Fátima — 4 h de visita', 'Fátima — 4 h de visite'), [377, 428, 468, 578, 651, 715]),
    (_n('Óbidos, Nazaré, Alcobaça e Fátima — 10 h', 'Óbidos, Nazaré, Alcobaça and Fátima — 10 h', 'Óbidos, Nazaré, Alcobaça y Fátima — 10 h', 'Óbidos, Nazaré, Alcobaça et Fátima — 10 h'), [440, 499, 545, 684, 764, 836]),
    (_n('Évora — 4 h de visita', 'Évora — 4 h visit', 'Évora — 4 h de visita', 'Évora — 4 h de visite'), [401, 453, 495, 608, 683, 750]),
    (_n('Évora, Arraiolos e Estremoz — 9 h', 'Évora, Arraiolos and Estremoz — 9 h', 'Évora, Arraiolos y Estremoz — 9 h', 'Évora, Arraiolos et Estremoz — 9 h'), [508, 570, 623, 766, 852, 931]),
    (_n('Coimbra e Buçaco — 12 h', 'Coimbra and Buçaco — 12 h', 'Coimbra y Buçaco — 12 h', 'Coimbra et Buçaco — 12 h'), [647, 721, 787, 966, None, None]),
    (_n('Porto — dia inteiro (4 h no Porto)', 'Porto — full day (4 h in Porto)', 'Oporto — día completo (4 h en Oporto)', 'Porto — journée complète (4 h à Porto)'), [707, 782, 849, 1007, None, None]),
    (_n('Algarve — 12 h'), [710, 788, 857, 1035, None, None]),
]

# Extras (secção 3 do documento, 25/11/2026)
NIGHT_EUR = 46                       # só tours e serviços à disposição, 20h00–07h30; transfers sem suplemento
NIGHT_FROM, NIGHT_TO = '20h00', '07h30'
EXTRA_15MIN = [9, 10, 12, 16, 17, 18]   # espera extra e paragem extra, por cada 15 min (E, V, Vito, S, Sprinter, Minibus)
ROUND_TRIP_PCT = 15                  # desconto no regresso, só reservas diretas no site
CAPACITY = [3, 6, 8, 3, 15, 21]      # passageiros (tabela da CM)

# Nomes do formulário de reserva (carrossel de destinos) que correspondem a uma linha da tabela.
# Destinos do carrossel que são uma região (Algarve, Arrábida, Comporta, Óbidos e Nazaré) ficam sem preço automático.
ALIASES = {
    'baixa · chiado': 'Lisboa (aeroporto ↔ cidade)', 'lisboa': 'Lisboa (aeroporto ↔ cidade)', 'lisbon': 'Lisboa (aeroporto ↔ cidade)',
    'lisbonne': 'Lisboa (aeroporto ↔ cidade)', 'vale do douro': 'Régua / Douro', 'douro valley': 'Régua / Douro',
    'valle del duero': 'Régua / Douro', 'vallée du douro': 'Régua / Douro', 'douro': 'Régua / Douro', 'régua': 'Régua / Douro',
    'oporto': 'Porto', 'troia': 'Tróia por barco ¹', 'tróia': 'Tróia por barco ¹', 'bussaco': 'Buçaco',
}
# Destinos do carrossel que são regiões: Óbidos e Nazaré têm linhas próprias; a Arrábida liga à tour; o Algarve fica sob orçamento.
TOUR_ALIASES = {'arrábida': 'Sesimbra, Arrábida e Setúbal — 8 h', 'arrabida': 'Sesimbra, Arrábida e Setúbal — 8 h'}
SPLIT = {'óbidos e nazaré': ['Óbidos', 'Nazaré'], 'óbidos and nazaré': ['Óbidos', 'Nazaré'], 'óbidos y nazaré': ['Óbidos', 'Nazaré'], 'óbidos et nazaré': ['Óbidos', 'Nazaré']}


def _check():
    for _, rows in TRANSFERS:
        for n, _km, p in rows:
            assert len(p) == 6 and all(p[i] < p[i + 1] for i in range(5)), n['pt']
    for n, p in TOURS:
        assert len(p) == 6, n['pt']


_check()


def lookup_json(lang):
    """Mapa nome-normalizado → preços, para o formulário de reserva (transfers e tours)."""
    tr, to = {}, {}
    for _, rows in TRANSFERS:
        for n, _km, p in rows:
            for x in n.values():
                tr[x.replace(' ¹', '').lower()] = p
    for a, target in ALIASES.items():
        for _, rows in TRANSFERS:
            for n, _km, p in rows:
                if n['pt'] == target:
                    tr[a] = p
    for n, p in TOURS:
        for x in n.values():
            to[x.lower()] = p
    tours_pt = {n['pt']: (n[lang], p) for n, p in TOURS}
    alias_tour = {a: tours_pt[t] for a, t in TOUR_ALIASES.items()}
    split = {k: [(x, tr[x.lower()]) for x in v] for k, v in SPLIT.items()}
    night = [x.lower() for n, _ in TOURS for x in n.values() if any(w in x for w in ('noite', 'night', 'noche', 'nuit'))]
    tours = [[n[lang], p] for n, p in TOURS]  # lista das tours tabeladas, para o passo 2 do formulário
    return {'tr': tr, 'tour': to, 'aliasTour': alias_tour, 'split': split, 'night': night, 'nightEur': NIGHT_EUR, 'tours': tours}


# D25: recolha fora de Lisboa = sem preço nem pagamento (os preços são a partir de Lisboa). Sítios da tabela + vizinhos e cidades que se escrevem muitas vezes ao lado de "Lisboa".
_OUT_EXTRA = """almada amadora queluz loures odivelas alges barreiro montijo seixal moita|vila franca de xira|alenquer azambuja lourinha bombarral cadaval
santarem aveiro braga guimaraes|viana do castelo|vila real|braganca guarda|castelo branco|portalegre elvas estremoz grandola|santiago do cacem|melides|portimao tavira loule|vila nova de milfontes|caldas da rainha|batalha
valencia barcelona granada malaga cordoba cadiz huelva vigo salamanca merida caceres|santiago de compostela|bilbao toledo zaragoza paris
espanha spain espana espagne franca france francia"""


def out_names():
    """Nomes sem acentos nem pontuação, em minúsculas."""
    import re
    import unicodedata
    fold = lambda v: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', v).encode('ascii', 'ignore').decode().lower()).strip()
    out = set()
    for _, rows in TRANSFERS:
        for n, _km, _p in rows:
            for x in n.values():
                out.add(fold(x))
    out |= {fold(a) for a in ALIASES}
    for x in list(out):
        if ' by ' in x or ' por ' in x or ' via ' in x or ' en ' in x:
            out.add(re.split(r' (?:by|por|via|en) ', x)[0])
    for part in re.split(r'[|\n]', _OUT_EXTRA):
        part = part.strip()
        multi = part.startswith(('vila ', 'viana ', 'castelo ', 'santiago ', 'caldas '))
        out |= {part} if multi else set(part.split())
    # 'serra de sintra', 'régua / douro' → também cada nome sozinho
    out |= {'regua', 'douro', 'obidos', 'nazare', 'arrabida'}
    return sorted(x for x in out if x and not re.search(r'lisbo|lisbon|baixa|chiado', x))
