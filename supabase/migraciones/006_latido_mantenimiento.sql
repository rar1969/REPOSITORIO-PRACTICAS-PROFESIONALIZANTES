-- 006 · Latido de mantenimiento
--
-- El plan gratuito de Supabase pausa el proyecto si no ve suficiente
-- actividad de base de datos en una semana. Una lectura liviana con la clave
-- pública no alcanzó (la base se pausó el 24-25/11/2026 aun con esas
-- consultas). Este latido hace una ESCRITURA real: actualiza una sola fila
-- con la fecha y hora, así que la tabla nunca crece.
--
-- Lo llama el flujo .github/workflows/mantener-activa-la-base.yml con:
--   POST /rest/v1/rpc/latido_mantenimiento

create table if not exists public.mantenimiento_latido (
  id smallint primary key default 1 check (id = 1),
  ultimo timestamptz not null default now(),
  total bigint not null default 0
);

alter table public.mantenimiento_latido enable row level security;
-- Sin políticas: nadie la lee ni la escribe directamente desde la API.

create or replace function public.latido_mantenimiento()
returns timestamptz
language sql
security definer
set search_path = public
as $$
  insert into public.mantenimiento_latido (id, ultimo, total)
  values (1, now(), 1)
  on conflict (id) do update
    set ultimo = now(), total = mantenimiento_latido.total + 1
  returning ultimo;
$$;

revoke all on function public.latido_mantenimiento() from public;
grant execute on function public.latido_mantenimiento() to anon, authenticated;
