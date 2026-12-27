# Dados da empresa e do site. Mudar aqui muda em todas as páginas e línguas.
# Depois de mudar: python3 _build/build.py  (gera os ficheiros .html)

SITE = 'https://darkdiamondluxury.pt'   # domínio próprio desde 26/11/2026
BRAND = 'Dark Diamond Luxury'

LEGAL = {
    'name': 'Artur Danilo, Unipessoal Lda',     # mudança de nome em curso: atualizar quando estiver registada
    'type': {'pt': 'Sociedade unipessoal por quotas', 'en': 'Single-member private limited company', 'es': 'Sociedad unipersonal de responsabilidad limitada', 'fr': 'Société unipersonnelle à responsabilité limitée'},
    'nipc': '515565458',
    'street': 'Av. Vergílio Ferreira, Lote 764, 6.º Esq.',
    'postcode': '1950-339',
    'city': 'Lisboa',
    'registry': {'pt': 'Conservatória do Registo Comercial de Lisboa', 'en': 'Lisbon Commercial Registry Office', 'es': 'Registro Mercantil de Lisboa', 'fr': 'Registre du commerce de Lisbonne'},
    'capital': '20.000 €',
    'rnaat': '682/2022',
}

PHONES = ['+351 932 666 254', '+351 960 033 622']
EMAIL = 'geral@darkdiamondluxury.pt'   # desde 27/11/2026 (antes: darkdiamondluxury@gmail.com)
WHATSAPP = '351932666254'   # número para onde o formulário de reserva envia (só números, com indicativo)
# Pedidos de reserva do formulário entram na app (tabela booking_requests, função submit_booking).
# A chave "anon" é pública por natureza: só deixa chamar a função que guarda pedidos, nada mais.
# Ambiente: PRÉ-PROD. Quando a app passar a produção, trocar pelos valores do projeto "despacho".
BOOKINGS_URL = 'https://ccwzqtdxugutkgdupgxc.supabase.co/rest/v1/rpc/submit_booking'
# Pagamento online (Stripe Checkout, funções pagar-reserva e stripe-webhook no Supabase).
# 'off' = sem pagamento · 'test' = só aparece com ?pagamento=teste no endereço · 'live' = para todos (só depois de ativar a conta Stripe)
PAY_MODE = 'live'   # ligado a 27/11/2026
PAY_URL = 'https://ccwzqtdxugutkgdupgxc.supabase.co/functions/v1/pagar-reserva'
# D17: chave PÚBLICA do projeto PostHog (Cloud EU). Vazia = o PostHog não carrega. Não é segredo (vai no browser), mas só o Fábio a cria.
POSTHOG_KEY = 'phc_uhFghbVQaxGPeEYSKrWG5oNUfqNZQhrkghFBFNZp4eVy'
BOOKINGS_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImNjd3pxdGR4dWd1dGtnZHVwZ3hjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTIwNjE1NTgsImV4cCI6MjEwNzYzNzU1OH0.xLQwoKKGOUXW3g4SN3B6wnRUcjO0EhXZ7dREUpzASBQ'
WHATSAPP_ALL = ['351932666254', '351960033622']   # ambos têm WhatsApp
INSTAGRAM = ''         # ex.: 'https://instagram.com/darkdiamondluxury' (se preenchido, aparece no rodapé)
# Perfis da empresa noutros sites: só entram nos dados estruturados (schema.org "sameAs"), não aparecem no site.
# Acrescentar aqui o Facebook, o TikTok, o Perfil Google e o TripAdvisor quando estiverem confirmados.
SAME_AS = ['https://www.instagram.com/darkdiamondluxury/']

# Linha "Veículo" das páginas de destino (27/12, aprovada pelo Fábio): curta; a lista completa (FLEET) fica nas agências, na página inicial e na reserva.
FLEET_SHORT = {'pt': 'Mercedes-Benz, do Classe E ao minibus de 21 lugares, conforme o grupo',
               'en': 'Mercedes-Benz, from the E-Class to a 21-seat minibus, to suit your group',
               'es': 'Mercedes-Benz, del Clase E al minibús de 21 plazas, según el grupo',
               'fr': 'Mercedes-Benz, de la Classe E au minibus de 21 places, selon le groupe'}
FLEET = {'fr': 'Mercedes-Benz Classe S, Classe E, Classe V, Vito, Sprinter et minibus de 21 places',
         'pt': 'Mercedes-Benz Classe S, Classe E, Classe V, Vito, Sprinter e minibus de 21 lugares',
         'en': 'Mercedes-Benz S-Class, E-Class, V-Class, Vito, Sprinter and a 21-seat minibus',
         'es': 'Mercedes-Benz Clase S, Clase E, Clase V, Vito, Sprinter y minibús de 21 plazas'}
LANGS_SPOKEN = {'pt': 'Português, inglês, espanhol e francês', 'en': 'Portuguese, English, Spanish and French', 'es': 'Portugués, inglés, español y francés', 'fr': 'Portugais, anglais, espagnol et français'}

COVERAGE = {'pt': 'Portugal, Espanha e França', 'en': 'Portugal, Spain and France', 'es': 'Portugal, España y Francia', 'fr': 'Portugal, Espagne et France'}

LANGS = ['en', 'pt', 'es', 'fr']      # a primeira é a da raiz do site (/)
LANG_NAME = {'en': 'EN', 'pt': 'PT', 'es': 'ES', 'fr': 'FR'}
LOCALE = {'en': 'en_GB', 'pt': 'pt_PT', 'es': 'es_ES', 'fr': 'fr_FR'}

# Endereço de cada página em cada língua.
SLUGS = {
    'home':     {'en': '/', 'pt': '/pt/', 'es': '/es/'},
    'agencies': {'en': '/agencies/', 'pt': '/pt/agencias/', 'es': '/es/agencias/'},
    'airport':  {'en': '/lisbon-airport-transfer/', 'pt': '/pt/transfer-aeroporto-lisboa/', 'es': '/es/traslado-aeropuerto-lisboa/'},
    'cruise':   {'en': '/lisbon-cruise-port-transfer/', 'pt': '/pt/transfer-terminal-cruzeiros-lisboa/', 'es': '/es/traslado-terminal-cruceros-lisboa/'},
    'chauffeur':   {'en': '/chauffeur-at-disposal-lisbon/', 'pt': '/pt/motorista-disposicao-lisboa/', 'es': '/es/chofer-a-disposicion-lisboa/'},
    'prices':      {'en': '/destinations-and-conditions/', 'pt': '/pt/destinos-e-condicoes/', 'es': '/es/destinos-y-condiciones/'},   # antiga página de preços (B12, 14/12)
    'tours':       {'en': '/private-tours-portugal/', 'pt': '/pt/tours-privados-portugal/', 'es': '/es/tours-privados-portugal/'},
    'events':      {'en': '/events-weddings-transport-portugal/', 'pt': '/pt/eventos-casamentos-transporte/', 'es': '/es/eventos-bodas-transporte/'},
    'longdistance': {'en': '/long-distance-transfers-portugal-spain/', 'pt': '/pt/transfers-longa-distancia/', 'es': '/es/traslados-larga-distancia/'},
    'd-sintra':   {'en': '/lisbon-to-sintra/', 'pt': '/pt/lisboa-sintra/', 'es': '/es/lisboa-sintra/'},
    'd-cascais':  {'en': '/lisbon-to-cascais/', 'pt': '/pt/lisboa-cascais/', 'es': '/es/lisboa-cascais/'},
    'd-comporta': {'en': '/lisbon-to-comporta/', 'pt': '/pt/lisboa-comporta/', 'es': '/es/lisboa-comporta/'},
    'd-evora':    {'en': '/lisbon-to-evora/', 'pt': '/pt/lisboa-evora/', 'es': '/es/lisboa-evora/'},
    'd-fatima':   {'en': '/lisbon-to-fatima/', 'pt': '/pt/lisboa-fatima/', 'es': '/es/lisboa-fatima/'},
    'd-algarve':  {'en': '/lisbon-to-algarve/', 'pt': '/pt/lisboa-algarve/', 'es': '/es/lisboa-algarve/'},
    'd-porto':    {'en': '/lisbon-to-porto/', 'pt': '/pt/lisboa-porto/', 'es': '/es/lisboa-oporto/'},
    'd-madrid':   {'en': '/lisbon-to-madrid/', 'pt': '/pt/lisboa-madrid/', 'es': '/es/lisboa-madrid/'},
    'd-sevilla':  {'en': '/lisbon-to-seville/', 'pt': '/pt/lisboa-sevilha/', 'es': '/es/lisboa-sevilla/'},
    'd-marbella': {'en': '/lisbon-to-marbella/', 'pt': '/pt/lisboa-marbella/', 'es': '/es/lisboa-marbella/'},
    'd-arrabida': {'en': '/lisbon-to-arrabida/', 'pt': '/pt/lisboa-arrabida/', 'es': '/es/lisboa-arrabida/'},
    'd-obidos':   {'en': '/lisbon-to-obidos-and-nazare/', 'pt': '/pt/lisboa-obidos-nazare/', 'es': '/es/lisboa-obidos-nazare/'},
    'd-douro':    {'en': '/lisbon-to-douro-valley/', 'pt': '/pt/lisboa-vale-do-douro/', 'es': '/es/lisboa-valle-del-duero/'},
    'privacy':  {'en': '/privacy/', 'pt': '/pt/privacidade/', 'es': '/es/privacidad/'},
    'terms':    {'en': '/terms/', 'pt': '/pt/termos/', 'es': '/es/terminos/'},
    'legal':    {'en': '/legal/', 'pt': '/pt/informacao-legal/', 'es': '/es/aviso-legal/'},
    'support':  {'en': '/support/', 'pt': '/pt/suporte/', 'es': '/es/soporte/'},
    'reviews':  {'en': '/review/', 'pt': '/pt/avaliar/', 'es': '/es/valorar/', 'fr': '/fr/avis/'},   # D10: link enviado aos clientes; fora do menu e do sitemap
}

# URLs da versão francesa (acrescentadas aos SLUGS acima)
_FR = {
    'home': '/fr/', 'agencies': '/fr/agences/', 'airport': '/fr/transfert-aeroport-lisbonne/',
    'cruise': '/fr/transfert-port-croisieres-lisbonne/', 'chauffeur': '/fr/chauffeur-a-disposition-lisbonne/',
    'prices': '/fr/destinations-et-conditions/', 'tours': '/fr/tours-prives-portugal/', 'events': '/fr/evenements-mariages-transport/',
    'longdistance': '/fr/transferts-longue-distance/',
    'd-sintra': '/fr/lisbonne-sintra/', 'd-cascais': '/fr/lisbonne-cascais/', 'd-comporta': '/fr/lisbonne-comporta/',
    'd-evora': '/fr/lisbonne-evora/', 'd-fatima': '/fr/lisbonne-fatima/', 'd-algarve': '/fr/lisbonne-algarve/',
    'd-porto': '/fr/lisbonne-porto/', 'd-madrid': '/fr/lisbonne-madrid/', 'd-sevilla': '/fr/lisbonne-seville/',
    'd-marbella': '/fr/lisbonne-marbella/', 'd-arrabida': '/fr/lisbonne-arrabida/',
    'd-obidos': '/fr/lisbonne-obidos-nazare/', 'd-douro': '/fr/lisbonne-vallee-du-douro/',
    'privacy': '/fr/confidentialite/', 'terms': '/fr/conditions/', 'legal': '/fr/mentions-legales/',
    'support': '/fr/assistance-app/',
}
for _k, _v in _FR.items():
    SLUGS[_k]['fr'] = _v

DESTS = ['d-sintra', 'd-cascais', 'd-arrabida', 'd-obidos', 'd-comporta', 'd-evora', 'd-fatima', 'd-algarve', 'd-porto', 'd-douro', 'd-madrid', 'd-sevilla', 'd-marbella']

# Endereços antigos que passam a reencaminhar.
REDIRECTS = {'/privacidade.html': SLUGS['privacy']['pt'], '/suporte.html': SLUGS['support']['pt'], '/avaliar/': SLUGS['reviews']['pt'],
             # B12 (14/12): a página de preços passou a Destinos e condições, sem valores
             '/prices/': SLUGS['prices']['en'], '/pt/precos/': SLUGS['prices']['pt'], '/es/precios/': SLUGS['prices']['es'], '/fr/tarifs/': SLUGS['prices']['fr']}

# Fotografias (Unsplash License), reutilizadas nas páginas.
IMG = {
    'van': 'https://images.unsplash.com/photo-1765461734605-34657fa04db2?auto=format&fit=crop&w=2000&q=70',
    'plane': 'https://images.unsplash.com/photo-1773673496557-e55445604766?auto=format&fit=crop&w=2000&q=70',
    'leather': 'https://images.unsplash.com/photo-1580929945040-a16adedf9f6a?auto=format&fit=crop&w=2000&q=70',
    'cruise': 'https://images.unsplash.com/photo-1599640842225-85d111c60e6b?auto=format&fit=crop&w=2000&q=70',
    'events': 'https://images.unsplash.com/photo-1768777277442-daa05eba8b89?auto=format&fit=crop&w=2000&q=70',
    'longdist': 'https://images.unsplash.com/photo-1724185022490-cf80fbc82888?auto=format&fit=crop&w=2000&q=70',
    'bridge': 'https://images.unsplash.com/photo-1558102400-72da9fdbecae?auto=format&fit=crop&w=2000&q=70',
    'd-sintra': 'https://images.unsplash.com/photo-1697394494123-c6c1323a14f7?auto=format&fit=crop&w=2000&q=70',
    'd-cascais': 'https://images.unsplash.com/photo-1587973878097-ef3aabd5eeaa?auto=format&fit=crop&w=2000&q=70',
    'd-comporta': 'https://images.unsplash.com/photo-1672825952732-ecef34882416?auto=format&fit=crop&w=2000&q=70',
    'd-evora': 'https://images.unsplash.com/photo-1644183521042-377da9d4aea3?auto=format&fit=crop&w=2000&q=70',
    'd-fatima': 'https://images.pexels.com/photos/30443719/pexels-photo-30443719.jpeg?auto=compress&cs=tinysrgb&w=2000',
    'd-algarve': 'https://images.pexels.com/photos/33887497/pexels-photo-33887497.jpeg?auto=compress&cs=tinysrgb&w=2000',
    'd-porto': 'https://images.unsplash.com/photo-1768565540385-5195e32bb44b?auto=format&fit=crop&w=2000&q=70',
    'd-madrid': 'https://images.unsplash.com/photo-1539037116277-4db20889f2d4?auto=format&fit=crop&w=2000&q=70',
    'd-sevilla': 'https://images.unsplash.com/photo-1661442196003-f2f6eb54bd94?auto=format&fit=crop&w=2000&q=70',
    'd-marbella': 'https://images.pexels.com/photos/28428861/pexels-photo-28428861.jpeg?auto=compress&cs=tinysrgb&w=2000',
    'd-arrabida': 'https://images.unsplash.com/photo-1590562221499-25e4d77051f8?auto=format&fit=crop&w=2000&q=70',
    'd-obidos': 'https://images.unsplash.com/photo-1742122208689-6f1f093a8e54?auto=format&fit=crop&w=2000&q=70',
    'd-douro': 'https://images.unsplash.com/photo-1724185022490-cf80fbc82888?auto=format&fit=crop&w=2000&q=70',
}


# ---------------------------------------------------------------------------------
# PREÇOS: a tabela vive em prices.py (versão de 25/11/2026). O formulário mostra o preço quando o destino
# (ou a tour) e a viatura estão na tabela; caso contrário, segue como pedido de orçamento.
PRICE_MODE = 'fixo'   # 'desde' mostra "desde 60 €"; 'fixo' mostra "60 €"
