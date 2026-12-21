-- 0054 · UTM das visitas ao site (D17, pedido do Fábio, 21/12/2026)
-- Cada visita (site_sessions) passa a guardar o utm_source, utm_medium e utm_campaign da página de entrada,
-- tal como vêm no endereço (ex.: ?utm_source=instagram&utm_medium=bio&utm_campaign=natal). Não são dados pessoais.
-- Os eventos (site_events, 0053) ligam-se à visita, por isso herdam os UTM pela visita.
-- Escreve só a Edge Function "site-sinal". Pode correr-se mais do que uma vez. Não muda dados existentes.
alter table public.site_sessions add column if not exists utm_source   text;
alter table public.site_sessions add column if not exists utm_medium   text;
alter table public.site_sessions add column if not exists utm_campaign text;
create index if not exists site_sessions_utm_campaign on public.site_sessions(company_id, utm_campaign) where utm_campaign is not null;
