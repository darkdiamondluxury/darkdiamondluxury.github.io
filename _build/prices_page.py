# Página Destinos e condições (antiga página de preços; PT/EN/ES/FR). Sem valores desde 14/12/2026 (B12).
from urllib.parse import quote
from prices import VEH_NAME, TRANSFERS, TOURS, NIGHT_FROM, NIGHT_TO, ROUND_TRIP_PCT, CAPACITY

# B12 (14/12/2026, pedido do Bruno): nenhum preço à vista antes do fim da reserva. Esta página deixou de ter a tabela:
# mostra os destinos e as tours com ligação para reservar, e as condições. Os valores continuam em prices.py (servidor).
TXT = {
    'pt': dict(title='Destinos e condições · Dark Diamond Luxury', desc='Transfers e tours privados em Lisboa, Portugal e Espanha: destinos, tours e condições do serviço.',
               crumb='Destinos e condições', h1='Destinos e condições', lead='Escolha o destino ou a tour para reservar. O preço final, com IVA e portagens incluídos, aparece no fim da reserva, depois de escolher a data, a viatura e deixar os seus contactos.',
               tr_h='Transfers', tr_p='Só ida, a partir do aeroporto ou de Lisboa.', troia='¹ Inclui a travessia de ferry da viatura e dos passageiros.',
               to_h='Tours', to_p='Por viatura, com motorista. Bilhetes de entrada em monumentos não incluídos.',
               q_h='Sob orçamento', q_p='Motorista à disposição, tours à medida, eventos, grupos de mais de 21 pessoas e destinos que não estão na lista. Diga-nos o que precisa e respondemos com o preço.',
               q=['Motorista à disposição', 'Tour à medida', 'Eventos e casamentos', 'Outro destino']),
    'en': dict(title='Destinations and conditions · Dark Diamond Luxury', desc='Private transfers and tours in Lisbon, Portugal and Spain: destinations, tours and service conditions.',
               crumb='Destinations and conditions', h1='Destinations and conditions', lead='Choose a destination or a tour to book. The final price, VAT and tolls included, is shown at the end of the booking, once you pick the date and vehicle and leave your contact details.',
               tr_h='Transfers', tr_p='One way, from the airport or Lisbon.', troia='¹ Includes the ferry crossing for the vehicle and passengers.',
               to_h='Tours', to_p='Per vehicle, with chauffeur. Monument entrance tickets not included.',
               q_h='On request', q_p='Chauffeur at disposal, tailor-made tours, events, groups of more than 21 people and destinations not on the list. Tell us what you need and we reply with the price.',
               q=['Chauffeur at disposal', 'Tailor-made tour', 'Events and weddings', 'Another destination']),
    'es': dict(title='Destinos y condiciones · Dark Diamond Luxury', desc='Traslados y tours privados en Lisboa, Portugal y España: destinos, tours y condiciones del servicio.',
               crumb='Destinos y condiciones', h1='Destinos y condiciones', lead='Elija el destino o el tour para reservar. El precio final, con IVA y peajes incluidos, aparece al final de la reserva, después de elegir la fecha y el vehículo y dejar sus datos de contacto.',
               tr_h='Traslados', tr_p='Solo ida, desde el aeropuerto o Lisboa.', troia='¹ Incluye el ferry del vehículo y de los pasajeros.',
               to_h='Tours', to_p='Por vehículo, con chófer. Entradas a monumentos no incluidas.',
               q_h='Bajo presupuesto', q_p='Chófer a disposición, tours a medida, eventos, grupos de más de 21 personas y destinos que no están en la lista. Díganos qué necesita y le respondemos con el precio.',
               q=['Chófer a disposición', 'Tour a medida', 'Eventos y bodas', 'Otro destino']),
    'fr': dict(title='Destinations et conditions · Dark Diamond Luxury', desc='Transferts et tours privés à Lisbonne, au Portugal et en Espagne : destinations, tours et conditions du service.',
               crumb='Destinations et conditions', h1='Destinations et conditions', lead="Choisissez une destination ou un tour pour réserver. Le prix final, TVA et péages inclus, s'affiche à la fin de la réservation, une fois la date et le véhicule choisis et vos coordonnées laissées.",
               tr_h='Transferts', tr_p="Aller simple, depuis l'aéroport ou Lisbonne.", troia='¹ Comprend la traversée en ferry du véhicule et des passagers.',
               to_h='Tours', to_p="Par véhicule, avec chauffeur. Billets d'entrée des monuments non inclus.",
               q_h='Sur devis', q_p="Chauffeur à disposition, tours sur mesure, événements, groupes de plus de 21 personnes et destinations hors liste. Dites-nous ce qu'il vous faut et nous répondons avec le prix.",
               q=['Chauffeur à disposition', 'Tour sur mesure', 'Événements et mariages', 'Autre destination']),
}


def money(v, lang):
    if lang == 'en':
        return f'€{v:,}'
    s = f'{v:,}'.replace(',', '\u00a0') if v >= 1000 and lang != 'es' else str(v)
    return f'{s} €'


def _book(home, svc, to, car='E'):
    return f'{home}?svc={svc}&amp;to={quote(to)}#reservar'


def prices_html(lang, home):
    t = TXT[lang]
    groups = ''
    for g, rows in TRANSFERS:
        items = ''
        for n, km, _p in rows:
            name = n[lang]
            svc = 4 if km >= 190 else 0
            items += f'<li><a href="{_book(home, svc, name.replace(" ¹", ""))}" data-l>{name}</a></li>'
        groups += f'<details class="dc-g" open><summary><h3>{g[lang]}</h3></summary><ul>{items}</ul></details>'
    tours = ''.join(f'<li><a href="{_book(home, 2, n[lang])}" data-l>{n[lang]}</a></li>' for n, _p in TOURS)
    qbtn = ''.join(f'<a class="btn{"" if i == 0 else " ghost"}" href="{home}?svc={s}#reservar">{lbl}</a>' for i, (s, lbl) in enumerate(zip((1, 2, 3, 4), t['q'])))
    return f'''<section class="sec dc"><div class="wrap">
<div class="pr-block" id="transfers"><h2 class="display">{t['tr_h']}</h2><p class="pr-note">{t['tr_p']}</p>
<div class="dc-grid">{groups}</div><p class="pr-foot">{t['troia']}</p></div>
<div class="pr-block" id="tours"><h2 class="display">{t['to_h']}</h2><p class="pr-note">{t['to_p']}</p><ul class="dc-tours">{tours}</ul></div>
</div></section>
<section class="sec alt" id="condicoes"><div class="wrap"><h2 class="display pr-exh">{EXTRAS_H[lang]}</h2><ul class="pr-ex">{''.join(f'<li>{x}</li>' for x in extras_items(lang))}</ul></div></section>
<section class="ctab" id="orcamento"><div class="wrap"><div><h2 class="display">{t['q_h']}</h2><p>{t['q_p']}</p></div><div class="actions">{qbtn}</div></div></section>
<script>document.querySelectorAll('.dc a[data-l]').forEach(a=>a.addEventListener('click',()=>{{if(window.gcEv)gcEv('destinos-reservar',location.pathname);}}));</script>'''


# Extras e condições: usados na página de preços (#condicoes) e nos termos.
EXTRAS_H = {'pt': 'Extras e condições', 'en': 'Extras and conditions', 'es': 'Extras y condiciones', 'fr': 'Extras et conditions'}


def extras_items(lang):
    n = VEH_NAME[lang]
    cap = ', '.join(f'{n[i]} {c}' for i, c in enumerate(CAPACITY))
    return {
        'pt': [f'<b>Suplemento noturno</b> em tours e serviços à disposição entre as {NIGHT_FROM} e as {NIGHT_TO}, já somado no preço final da reserva. Os transfers custam o mesmo a qualquer hora, e as tours noturnas já o incluem.',
               f'<b>Espera extra e paragens extra</b> (paragens só se combinadas na reserva), cobradas por cada 15 minutos; o valor da sua viatura aparece no fim da reserva. A espera incluída é de 120 minutos no aeroporto, a contar da aterragem, e de 30 minutos nos outros locais.',
               '<b>Cadeiras de criança:</b> grátis, pedidas na reserva.',
               '<b>Golfe ou bicicletas:</b> sem custo, avisando na reserva. Obrigam a Classe V ou superior.',
               f'<b>Ida e volta:</b> {ROUND_TRIP_PCT} % de desconto no regresso, só em reservas diretas no site. Não se aplica a reservas feitas através de parceiros.',
               '<b>Cancelamento</b> sem penalização até 24 h antes (48 h em longa distância, eventos e serviços à disposição). Custos de processamento do pagamento (3 %) não reembolsáveis em caso de cancelamento.',
               f'<b>Lotação</b> (passageiros): {cap}. Para mais de 21 pessoas, enviamos orçamento.'],
        'en': [f'<b>Night supplement</b> on tours and chauffeur-at-disposal services between {NIGHT_FROM.replace("h", ":")} and {NIGHT_TO.replace("h", ":")}, already added to the final price when you book. Transfers cost the same at any time, and night tours already include it.',
               f'<b>Extra waiting and extra stops</b> (stops only if agreed when booking), charged per 15 minutes; the rate for your vehicle is shown at the end of the booking. Waiting included: 120 minutes at the airport, from landing, and 30 minutes elsewhere.',
               '<b>Child seats:</b> free, requested when booking.',
               '<b>Golf bags or bicycles:</b> no charge, if mentioned when booking. They require a V-Class or larger.',
               f'<b>Return trip:</b> {ROUND_TRIP_PCT}% off the return journey, only on direct bookings through the site. It does not apply to bookings made through partners.',
               '<b>Cancellation</b> without penalty up to 24 h before (48 h for long distance, events and chauffeur-at-disposal services). Payment processing costs (3%) are not refundable if you cancel.',
               f'<b>Capacity</b> (passengers): {cap}. For more than 21 people, we send a quote.'],
        'es': [f'<b>Suplemento nocturno</b> en tours y servicios a disposición entre las {NIGHT_FROM.replace("h", ":")} y las {NIGHT_TO.replace("h", ":")}, ya sumado en el precio final de la reserva. Los traslados cuestan lo mismo a cualquier hora, y los tours nocturnos ya lo incluyen.',
               f'<b>Espera adicional y paradas adicionales</b> (paradas solo si se acuerdan al reservar), cobradas por cada 15 minutos; el importe de su vehículo aparece al final de la reserva. Espera incluida: 120 minutos en el aeropuerto, desde el aterrizaje, y 30 minutos en otros lugares.',
               '<b>Sillas infantiles:</b> gratis, pedidas al reservar.',
               '<b>Golf o bicicletas:</b> sin coste, avisando al reservar. Requieren Clase V o superior.',
               f'<b>Ida y vuelta:</b> {ROUND_TRIP_PCT} % de descuento en la vuelta, solo en reservas directas en la web. No se aplica a reservas hechas a través de colaboradores.',
               '<b>Cancelación</b> sin penalización hasta 24 h antes (48 h en larga distancia, eventos y servicios a disposición). Gastos de procesamiento del pago (3 %) no reembolsables en caso de cancelación.',
               f'<b>Capacidad</b> (pasajeros): {cap}. Para más de 21 personas, le enviamos presupuesto.'],
        'fr': [f'<b>Supplément de nuit</b> sur les tours et les services à disposition entre {NIGHT_FROM} et {NIGHT_TO}, déjà ajouté au prix final de la réservation. Les transferts coûtent le même prix à toute heure, et les tours de nuit l\'incluent déjà.',
               f'<b>Attente et arrêts supplémentaires</b> (arrêts uniquement s\'ils sont convenus à la réservation), facturés par tranche de 15 minutes ; le tarif de votre véhicule s\'affiche à la fin de la réservation. Attente incluse : 120 minutes à l\'aéroport, à partir de l\'atterrissage, et 30 minutes ailleurs.',
               '<b>Sièges enfants :</b> gratuits, demandés à la réservation.',
               '<b>Golf ou vélos :</b> sans frais, en le signalant à la réservation. Ils exigent une Classe V ou supérieure.',
               f'<b>Aller-retour :</b> {ROUND_TRIP_PCT} % de réduction sur le retour, uniquement pour les réservations directes sur le site. Ne s\'applique pas aux réservations faites via des partenaires.',
               '<b>Annulation</b> sans pénalité jusqu\'à 24 h avant (48 h pour la longue distance, les événements et les services à disposition). Frais de traitement du paiement (3 %) non remboursables en cas d\'annulation.',
               f'<b>Capacité</b> (passagers) : {cap}. Au-delà de 21 personnes, nous envoyons un devis.'],
    }[lang]
