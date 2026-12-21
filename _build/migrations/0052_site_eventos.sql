-- 0052 · Eventos do site: o que as pessoas fazem em cada visita (D17, pedido do Fábio, 21/12/2026)
--
-- O que faz, em linguagem simples:
--   site_events guarda uma linha por ação numa visita ao site (site_sessions, migração 0050):
--   até onde desceu na página, quanto tempo cada secção da página inicial esteve no ecrã, cliques nos botões
--   importantes, cada passo e campo do formulário de reserva (tempo e erros, NUNCA o que se escreveu),
--   a resposta a "O que faltou?", a resposta a "Como nos conheceu?" e a escolha no aviso de cookies.
--   Não guarda dados pessoais: só o nome da ação, a página e números/códigos curtos.
-- Quem escreve aqui é só a Edge Function "site-sinal" (chave de servidor). Quem lê: quem vê as visitas na app
-- (administrador ou escritório com "can_money"), como em site_sessions.
-- Os eventos com mais de 25 meses são apagados pelo despertador site_sweep (de 10 em 10 minutos).
-- Pode correr-se mais do que uma vez. Não muda dados existentes.

create table if not exists public.site_events (
  id          bigint generated always as identity primary key,
  session_id  uuid not null references public.site_sessions(id) on delete cascade,
  company_id  uuid not null references public.companies(id) on delete cascade,
  at          timestamptz not null default now(),
  kind        text not null check (kind in ('scroll','seccao','clique','passo','campo','erro','destino_livre',
                                            'pagamento_falhou','saida','faltou','conheceu','consentimento')),
  path        text,
  data        jsonb not null default '{}'::jsonb
);
create index if not exists site_events_company_at on public.site_events(company_id, at desc);
create index if not exists site_events_session on public.site_events(session_id);
create index if not exists site_events_kind_at on public.site_events(company_id, kind, at desc);
alter table public.site_events enable row level security;
revoke all on public.site_events from anon, authenticated;
grant select on public.site_events to authenticated;
grant all on public.site_events to service_role;
drop policy if exists "finanças veem eventos do site" on public.site_events;
create policy "finanças veem eventos do site" on public.site_events for select
  using (company_id = public.my_company() and public.can_money());

-- Apagar eventos antigos (25 meses) sem mexer no despertador da 0050: um trabalho à parte, uma vez por dia às 04:17.
create or replace function public.site_events_sweep() returns void
language sql security definer set search_path = public as
$$ delete from site_events where at < now() - interval '25 months' $$;
revoke all on function public.site_events_sweep() from public, anon, authenticated;
select cron.unschedule('site_events_sweep') where exists (select 1 from cron.job where jobname = 'site_events_sweep');
select cron.schedule('site_events_sweep', '17 4 * * *', $$select public.site_events_sweep()$$);
