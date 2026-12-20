# Experiências (D12/D14, 20/12/2026): uma secção nas páginas de destino que já existem + uma faixa na página inicial.
# Textos aprovados pelo Fábio (cofre: Projetos/DDL-site/Experiencias.md). PT de Cascais, Porto e Fátima = versão PT aprovada;
# o resto traduzido do inglês no mesmo tom. Sem preços; a única promessa é a espera em cada paragem.
from urllib.parse import quote

UI = {
    'en': dict(facts='Good to know', close='Every journey is private and tailored to you.', btn='Reserve this experience',
               band_h='Experiences', band_p='Private days from Lisbon, with your chauffeur at your side.', more='Discover'),
    'pt': dict(facts='A saber', close='Cada viagem é privada e feita à sua medida.', btn='Reservar esta experiência',
               band_h='Experiências', band_p='Dias privados a partir de Lisboa, com o seu motorista ao lado.', more='Descobrir'),
    'es': dict(facts='Conviene saber', close='Cada viaje es privado y hecho a su medida.', btn='Reservar esta experiencia',
               band_h='Experiencias', band_p='Días privados desde Lisboa, con su chófer a su lado.', more='Descubrir'),
    'fr': dict(facts='Bon à savoir', close='Chaque voyage est privé et conçu pour vous.', btn='Réserver cette expérience',
               band_h='Expériences', band_p='Des journées privées au départ de Lisbonne, avec votre chauffeur à vos côtés.', more='Découvrir'),
}
WAIT = {'en': 'Your chauffeur waits for you at each stop.', 'pt': 'O motorista espera por si em cada paragem.',
        'es': 'Su chófer le espera en cada parada.', 'fr': 'Votre chauffeur vous attend à chaque arrêt.'}
CAR = {'en': 'Travel in a Mercedes-Benz E-Class or V-Class.', 'pt': 'Mercedes-Benz Classe E ou Classe V.',
       'es': 'Viaje en un Mercedes-Benz Clase E o Clase V.', 'fr': 'Voyage en Mercedes-Benz Classe E ou Classe V.'}

# tour = nome da tour na tabela (prices.TOURS), para o botão abrir a reserva já com ela escolhida
EXP = {
 'd-sintra': dict(tour='Sintra e Cascais — 4 h', card={'en': 'Sintra & Cascais', 'pt': 'Sintra e Cascais', 'es': 'Sintra y Cascais', 'fr': 'Sintra et Cascais'},
  en=dict(h='Sintra &amp; Cascais — A Private Day Along the Atlantic Coast', sub='A private day along the Atlantic coast',
    p=['A short drive from Lisbon, Sintra was for centuries the summer retreat of Portuguese kings and poets. Its romantic palaces rise from a forested hillside that Lord Byron called a “glorious Eden”, and today the whole landscape is a UNESCO World Heritage Site.',
       'With your chauffeur at your side, the day unfolds at your own pace. We usually begin early, before the crowds, at the Pena Palace or the gardens and mysterious initiation well of Quinta da Regaleira. Later, the road winds down through the Sintra hills to Cabo da Roca, the westernmost point of mainland Europe, and along the wild beaches of Guincho, before reaching the elegant seaside town of Cascais for a late lunch by the marina.'],
    facts=['Duration: a half day (around 4 hours) or a full day (around 8 hours), shaped around your interests.',
           'Best time: early morning, when the palaces are quiet and the light on the coast is at its finest.']),
  pt=dict(h='Sintra e Cascais — Um dia privado ao longo da costa atlântica', sub='Um dia privado ao longo da costa atlântica',
    p=['A pouca distância de Lisboa, Sintra foi durante séculos o refúgio de verão de reis e poetas portugueses. Os seus palácios românticos erguem-se numa encosta arborizada a que Lord Byron chamou um «glorioso Éden», e hoje toda a paisagem é Património Mundial da UNESCO.',
       'Com o seu motorista ao lado, o dia corre ao seu ritmo. Começamos habitualmente cedo, antes das multidões, no Palácio da Pena ou nos jardins e no misterioso poço iniciático da Quinta da Regaleira. Mais tarde, a estrada desce pela serra de Sintra até ao Cabo da Roca, o ponto mais ocidental da Europa continental, e acompanha as praias selvagens do Guincho, antes de chegar à elegante vila de Cascais para um almoço tardio junto à marina.'],
    facts=['Duração: meio dia (cerca de quatro horas) ou um dia inteiro (cerca de oito horas), à medida dos seus interesses.',
           'Melhor altura: de manhã cedo, quando os palácios estão tranquilos e a luz na costa está no seu melhor.']),
  es=dict(h='Sintra y Cascais — Un día privado a lo largo de la costa atlántica', sub='Un día privado a lo largo de la costa atlántica',
    p=['A poca distancia de Lisboa, Sintra fue durante siglos el refugio estival de reyes y poetas portugueses. Sus palacios románticos se alzan en una ladera boscosa que Lord Byron llamó un «glorioso Edén», y hoy todo el paisaje es Patrimonio Mundial de la UNESCO.',
       'Con su chófer a su lado, el día transcurre a su ritmo. Solemos empezar temprano, antes de las multitudes, en el Palacio da Pena o en los jardines y el misterioso pozo iniciático de la Quinta da Regaleira. Más tarde, la carretera desciende por la sierra de Sintra hasta el Cabo da Roca, el punto más occidental de la Europa continental, y recorre las playas salvajes de Guincho, antes de llegar a la elegante villa de Cascais para un almuerzo tardío junto al puerto deportivo.'],
    facts=['Duración: medio día (unas cuatro horas) o un día completo (unas ocho horas), según sus intereses.',
           'Mejor momento: a primera hora de la mañana, cuando los palacios están tranquilos y la luz de la costa es más bella.']),
  fr=dict(h='Sintra et Cascais — Une journée privée le long de la côte atlantique', sub='Une journée privée le long de la côte atlantique',
    p=['À quelques kilomètres de Lisbonne, Sintra fut pendant des siècles la retraite estivale des rois et des poètes portugais. Ses palais romantiques s’élèvent sur une colline boisée que Lord Byron appelait un « glorieux Éden », et tout le paysage est aujourd’hui inscrit au patrimoine mondial de l’UNESCO.',
       'Avec votre chauffeur à vos côtés, la journée se déroule à votre rythme. Nous commençons généralement tôt, avant la foule, au palais de Pena ou dans les jardins et le mystérieux puits initiatique de la Quinta da Regaleira. Plus tard, la route descend à travers la serra de Sintra jusqu’au cap da Roca, le point le plus occidental de l’Europe continentale, puis longe les plages sauvages de Guincho avant d’atteindre l’élégante ville balnéaire de Cascais pour un déjeuner tardif au bord de la marina.'],
    facts=['Durée : une demi-journée (environ quatre heures) ou une journée complète (environ huit heures), selon vos envies.',
           'Meilleur moment : tôt le matin, quand les palais sont calmes et que la lumière sur la côte est la plus belle.'])),

 'd-cascais': dict(tour='Estoril e Cascais à noite — 3h30', link='d-sintra',
  en=dict(h='Estoril &amp; Cascais by Night',
    p=['As the sun sets over the Atlantic, the coast between Lisbon and Cascais takes on a different light. The seaside road follows the ocean from Belém, passes Estoril, with its casino and illuminated gardens, and ends at the bay of Cascais, a former fishing village that became a retreat for European royalty.',
       'With your chauffeur at your side, the evening unfolds at your own pace: a stroll along the marina, a dinner of fresh fish in the historic centre, and the return to Lisbon without a thought for parking or timetables.'],
    facts=['Duration: around three and a half hours.', 'Best time: late afternoon, to catch the sunset along the coast road.'],
    link='By day, Cascais is part of our private day through Sintra &amp; Cascais'),
  pt=dict(h='Estoril e Cascais à noite',
    p=['Quando o sol se põe sobre o Atlântico, a costa entre Lisboa e Cascais ganha outra luz. A estrada marginal acompanha o mar desde Belém, passa pelo Estoril, com o seu casino e os jardins iluminados, e termina na baía de Cascais, antiga vila de pescadores que se tornou refúgio da realeza europeia.',
       'Com o seu motorista ao lado, a noite corre ao seu ritmo: um passeio junto à marina, um jantar de peixe fresco no centro histórico, e o regresso a Lisboa sem pensar em estacionamento nem em horários.'],
    facts=['Duração: cerca de três horas e meia.', 'Melhor altura: ao fim da tarde, para apanhar o pôr do sol na marginal.'],
    link='De dia, Cascais faz parte do nosso dia privado por Sintra e Cascais'),
  es=dict(h='Estoril y Cascais de noche',
    p=['Cuando el sol se pone sobre el Atlántico, la costa entre Lisboa y Cascais adquiere otra luz. La carretera junto al mar sigue el océano desde Belém, pasa por Estoril, con su casino y sus jardines iluminados, y termina en la bahía de Cascais, antigua aldea de pescadores que se convirtió en refugio de la realeza europea.',
       'Con su chófer a su lado, la noche transcurre a su ritmo: un paseo junto al puerto deportivo, una cena de pescado fresco en el centro histórico y el regreso a Lisboa sin pensar en aparcamiento ni en horarios.'],
    facts=['Duración: unas tres horas y media.', 'Mejor momento: al final de la tarde, para ver la puesta de sol en la carretera de la costa.'],
    link='De día, Cascais forma parte de nuestro día privado por Sintra y Cascais'),
  fr=dict(h='Estoril et Cascais de nuit',
    p=['Quand le soleil se couche sur l’Atlantique, la côte entre Lisbonne et Cascais prend une autre lumière. La route du bord de mer suit l’océan depuis Belém, passe par Estoril, avec son casino et ses jardins illuminés, et s’achève dans la baie de Cascais, ancien village de pêcheurs devenu refuge de la royauté européenne.',
       'Avec votre chauffeur à vos côtés, la soirée se déroule à votre rythme : une promenade le long de la marina, un dîner de poisson frais dans le centre historique, et le retour à Lisbonne sans penser au stationnement ni aux horaires.'],
    facts=['Durée : environ trois heures et demie.', 'Meilleur moment : en fin d’après-midi, pour le coucher du soleil sur la route côtière.'],
    link='De jour, Cascais fait partie de notre journée privée à Sintra et Cascais')),

 'd-porto': dict(tour='Porto — dia inteiro (4 h no Porto)', card={'en': 'Porto', 'pt': 'Porto', 'es': 'Oporto', 'fr': 'Porto'},
  en=dict(h='Porto in a Day, from Lisbon', sub='In a day, from Lisbon',
    p=['Around three hours by road separate Lisbon from Porto, the city that gave its name to the wine and to Portugal itself. Its historic centre, with the Ribeira district leaning over the Douro, is a UNESCO World Heritage Site.',
       'With your chauffeur at your side, you arrive in Porto by mid-morning and have four hours for the city: the Ribeira and the Dom Luís I Bridge, the Port wine cellars of Vila Nova de Gaia on the opposite bank, and the streets of the Baixa up to the Clérigos Tower. In the late afternoon, you return to Lisbon at an unhurried pace.'],
    facts=['Duration: a full day, with around four hours in Porto.', 'Best time: an early start, to enjoy the morning light over the river.']),
  pt=dict(h='O Porto num dia, a partir de Lisboa', sub='Num dia, a partir de Lisboa',
    p=['Cerca de três horas de estrada separam Lisboa do Porto, a cidade que deu nome ao vinho e a Portugal. O centro histórico, com a Ribeira debruçada sobre o Douro, é Património Mundial da UNESCO.',
       'Com o seu motorista ao lado, chega ao Porto a meio da manhã e tem quatro horas para a cidade: a Ribeira e a Ponte D. Luís I, as caves de vinho do Porto em Vila Nova de Gaia, na outra margem, e as ruas da Baixa até à Torre dos Clérigos. Ao fim da tarde, regressa a Lisboa sem pressa.'],
    facts=['Duração: um dia inteiro, com cerca de quatro horas no Porto.', 'Melhor altura: saída cedo, para aproveitar a luz da manhã sobre o rio.']),
  es=dict(h='Oporto en un día, desde Lisboa', sub='En un día, desde Lisboa',
    p=['Unas tres horas de carretera separan Lisboa de Oporto, la ciudad que dio nombre al vino y al propio Portugal. Su centro histórico, con el barrio de la Ribeira asomado al Duero, es Patrimonio Mundial de la UNESCO.',
       'Con su chófer a su lado, llega a Oporto a media mañana y dispone de cuatro horas para la ciudad: la Ribeira y el puente Don Luis I, las bodegas de vino de Oporto en Vila Nova de Gaia, en la otra orilla, y las calles de la Baixa hasta la Torre de los Clérigos. A última hora de la tarde, regresa a Lisboa sin prisas.'],
    facts=['Duración: un día completo, con unas cuatro horas en Oporto.', 'Mejor momento: salir temprano, para disfrutar de la luz de la mañana sobre el río.']),
  fr=dict(h='Porto en une journée, depuis Lisbonne', sub='En une journée, depuis Lisbonne',
    p=['Environ trois heures de route séparent Lisbonne de Porto, la ville qui a donné son nom au vin et au Portugal lui-même. Son centre historique, avec le quartier de la Ribeira penché sur le Douro, est inscrit au patrimoine mondial de l’UNESCO.',
       'Avec votre chauffeur à vos côtés, vous arrivez à Porto en milieu de matinée et disposez de quatre heures pour la ville : la Ribeira et le pont Dom Luís Ier, les caves de vin de Porto à Vila Nova de Gaia, sur l’autre rive, et les rues de la Baixa jusqu’à la tour des Clérigos. En fin d’après-midi, vous rentrez à Lisbonne sans vous presser.'],
    facts=['Durée : une journée complète, dont environ quatre heures à Porto.', 'Meilleur moment : un départ matinal, pour profiter de la lumière du matin sur le fleuve.'])),

 'd-fatima': dict(tour='Fátima — 4 h de visita', card={'en': 'Fátima', 'pt': 'Fátima', 'es': 'Fátima', 'fr': 'Fátima'},
  en=dict(h='Fátima, a Day of Reflection', sub='A day of reflection',
    p=['Around an hour and a half north of Lisbon, the Sanctuary of Fátima has welcomed pilgrims from all over the world since the apparitions of 1917. The vast esplanade, the Chapel of the Apparitions and the Basilica of Our Lady of the Rosary invite silence, whatever the faith of those who visit.',
       'With your chauffeur at your side, you have around four hours at the sanctuary, at your own pace. Should you wish to extend the day, the journey can also take in Óbidos, a medieval town within its walls, Nazaré and the Monastery of Alcobaça, a UNESCO World Heritage Site.'],
    facts=['Duration: around four hours in Fátima, or a full day (around ten hours) with Óbidos, Nazaré and Alcobaça.',
           'Best time: the morning, before the groups arrive.', 'On 13 May and 13 October, the great pilgrimages fill the sanctuary.']),
  pt=dict(h='Fátima, um dia de recolhimento', sub='Um dia de recolhimento',
    p=['A cerca de uma hora e meia a norte de Lisboa, o Santuário de Fátima recebe peregrinos de todo o mundo desde as aparições de 1917. O grande recinto, a Capelinha das Aparições e a Basílica de Nossa Senhora do Rosário convidam ao silêncio, seja qual for a fé de quem os visita.',
       'Com o seu motorista ao lado, tem cerca de quatro horas no santuário, ao seu ritmo. Se quiser alargar o dia, a viagem pode passar também por Óbidos, vila medieval dentro de muralhas, pela Nazaré e pelo Mosteiro de Alcobaça, Património Mundial da UNESCO.'],
    facts=['Duração: cerca de quatro horas em Fátima, ou um dia inteiro (cerca de dez horas) com Óbidos, Nazaré e Alcobaça.',
           'Melhor altura: de manhã, antes da chegada dos grupos.', 'Nos dias 13 de maio e 13 de outubro, as grandes peregrinações enchem o santuário.']),
  es=dict(h='Fátima, un día de recogimiento', sub='Un día de recogimiento',
    p=['A una hora y media al norte de Lisboa, el Santuario de Fátima recibe a peregrinos de todo el mundo desde las apariciones de 1917. La gran explanada, la Capilla de las Apariciones y la Basílica de Nuestra Señora del Rosario invitan al silencio, sea cual sea la fe de quien los visita.',
       'Con su chófer a su lado, dispone de unas cuatro horas en el santuario, a su ritmo. Si desea ampliar el día, el viaje puede pasar también por Óbidos, villa medieval dentro de sus murallas, por Nazaré y por el Monasterio de Alcobaça, Patrimonio Mundial de la UNESCO.'],
    facts=['Duración: unas cuatro horas en Fátima, o un día completo (unas diez horas) con Óbidos, Nazaré y Alcobaça.',
           'Mejor momento: por la mañana, antes de la llegada de los grupos.', 'El 13 de mayo y el 13 de octubre, las grandes peregrinaciones llenan el santuario.']),
  fr=dict(h='Fátima, une journée de recueillement', sub='Une journée de recueillement',
    p=['À environ une heure et demie au nord de Lisbonne, le sanctuaire de Fátima accueille des pèlerins du monde entier depuis les apparitions de 1917. La vaste esplanade, la chapelle des Apparitions et la basilique Notre-Dame-du-Rosaire invitent au silence, quelle que soit la foi de ceux qui les visitent.',
       'Avec votre chauffeur à vos côtés, vous disposez d’environ quatre heures au sanctuaire, à votre rythme. Si vous souhaitez prolonger la journée, le voyage peut aussi passer par Óbidos, ville médiévale entourée de remparts, par Nazaré et par le monastère d’Alcobaça, inscrit au patrimoine mondial de l’UNESCO.'],
    facts=['Durée : environ quatre heures à Fátima, ou une journée complète (environ dix heures) avec Óbidos, Nazaré et Alcobaça.',
           'Meilleur moment : le matin, avant l’arrivée des groupes.', 'Les 13 mai et 13 octobre, les grands pèlerinages remplissent le sanctuaire.'])),
}
BAND = ['d-sintra', 'd-porto', 'd-fatima']   # faixa da página inicial


def tour_name(key, lang):
    import prices
    for n, _p in prices.TOURS:
        if n['pt'] == EXP[key]['tour']:
            return n[lang]
    raise KeyError(EXP[key]['tour'])


def book_href(key, lang, home):
    return f'{home}?svc=2&amp;to={quote(tour_name(key, lang))}#reservar'


def section_html(key, lang, home, url):
    """Secção da experiência numa página de destino (logo a seguir ao topo)."""
    e, u, c = EXP[key], UI[lang], EXP[key][lang]
    body = ''.join(f'<p>{p}</p>' for p in c['p'])
    facts = c['facts'] + [WAIT[lang], CAR[lang]]
    body += f'<h3 class="xp-h">{u["facts"]}</h3><ul class="ticks">' + ''.join(f'<li>{x}</li>' for x in facts) + '</ul>'
    if c.get('link'):
        body += f'<p class="xp-link"><a href="{url(e["link"], lang)}#experiencia">{c["link"]} <span aria-hidden="true">→</span></a></p>'
    body += (f'<p class="xp-close">{u["close"]}</p>'
             f'<div class="actions"><a class="btn dark" href="{book_href(key, lang, home)}" data-xp="{key}">{u["btn"]}</a></div>')
    return (f'<section class="sec bone xp" id="experiencia"><div class="wrap split">'
            f'<h2 class="display">{c["h"]}</h2><div class="body">{body}</div></div></section>')


def band_html(lang, url, imgtag, img):
    """Faixa da página inicial: 3 experiências com foto."""
    u = UI[lang]
    cards = ''
    for k in BAND:
        e = EXP[k]
        cards += (f'<a class="xp-card" href="{url(k, lang)}#experiencia">'
                  f'<div class="xp-img">{imgtag(img[k])}</div>'
                  f'<div class="xp-txt"><h3>{e["card"][lang]}</h3><p>{e[lang]["sub"]}</p><span class="xp-more">{u["more"]} <span aria-hidden="true">→</span></span></div></a>')
    return (f'<section class="xpband" id="experiencias" aria-labelledby="xp-h"><div class="xpband-in">'
            f'<h2 class="display" id="xp-h">{u["band_h"]}</h2><p class="xpband-p">{u["band_p"]}</p>'
            f'<div class="xp-cards">{cards}</div></div></section>')
