-- 0061_site_pessoa.sql (D21, 27/12/2026, autorizada pelo Fábio para pré-produção e produção)
-- Distinguir pessoas de robôs nas visitas ao site.
-- human_at: momento em que a visita mostrou ser de uma pessoa. human_by: como se soube:
--   'gesto'    = toque, tecla, roda ou movimento do rato (o site não diz qual);
--   'tempo'    = 10 s com a página à vista, sem gesto;
--   'estimado' = visitas anteriores a esta migração, por regra aproximada
--                (mais de uma página, reserva começada ou 10 s ou mais entre o primeiro e o último sinal).
-- Vazio = sem sinal de pessoa (provável robô ou visita que saiu logo). Nada se apaga.
alter table public.site_sessions
  add column if not exists human_at timestamptz,
  add column if not exists human_by text;

do $$ begin
  if not exists (select 1 from pg_constraint where conname = 'site_sessions_human_by_ok') then
    alter table public.site_sessions add constraint site_sessions_human_by_ok
      check (human_by is null or human_by in ('gesto', 'tempo', 'estimado'));
  end if;
end $$;

update public.site_sessions
   set human_at = created_at, human_by = 'estimado'
 where human_at is null
   and (pages > 1 or form_started_at is not null or last_at - created_at >= interval '10 seconds');
