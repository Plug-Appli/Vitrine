-- Plug Design V185 — préflight Supabase STRICTEMENT EN LECTURE
-- À exécuter dans SQL Editor sur un projet DE PRÉPRODUCTION.
-- Ce script ne crée, ne modifie et ne supprime aucun objet.
-- Il ne remplace ni la chaîne de migrations complète, ni les tests RLS.

-- 1) Version de PostgreSQL et extensions attendues.
select current_database() as database_name,
       current_setting('server_version') as postgres_version,
       extname, extversion
from pg_extension
where extname in ('pgcrypto', 'uuid-ossp')
order by extname;

-- 2) Historique Supabase enregistré (si la table existe).
select to_regclass('supabase_migrations.schema_migrations') as migration_history_table;
-- À lancer seulement si la requête précédente renvoie une table :
-- select version, name from supabase_migrations.schema_migrations order by version;

-- 3) Présence des tables du cœur multi-boutique.
with expected(table_name) as (values
 ('central_boutiques'), ('central_memberships'), ('central_runtime_status'),
 ('tenant_products'), ('tenant_categories'), ('tenant_settings'), ('tenant_orders'),
 ('tenant_bookings'), ('tenant_business_records'), ('tenant_order_assignments'),
 ('tenant_courier_sessions'), ('tenant_courier_live_positions'),
 ('tenant_media'), ('tenant_rate_limits')
)
select e.table_name,
       to_regclass('public.' || e.table_name) is not null as exists
from expected e order by e.table_name;

-- 4) Tables publiques métier : RLS activée et forcée.
select n.nspname as schema_name, c.relname as table_name,
       c.relrowsecurity as rls_enabled,
       c.relforcerowsecurity as rls_forced
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where n.nspname = 'public' and c.relkind = 'r'
  and (c.relname like 'tenant_%' or c.relname like 'central_%')
order by c.relname;

-- 5) Politiques RLS présentes (l'absence de politique peut être voulue
-- si tout accès direct est refusé et passe exclusivement par service_role).
select schemaname, tablename, policyname, roles, cmd, qual, with_check
from pg_policies
where schemaname = 'public'
  and (tablename like 'tenant_%' or tablename like 'central_%')
order by tablename, policyname;

-- 6) Fonctions métier versionnées et paramètres de sécurité.
select n.nspname as schema_name, p.proname as function_name,
       pg_get_function_identity_arguments(p.oid) as arguments,
       p.prosecdef as security_definer,
       p.proconfig as function_settings
from pg_proc p join pg_namespace n on n.oid = p.pronamespace
where n.nspname = 'public'
  and (p.proname like 'tenant_%' or p.proname like 'central_%')
order by p.proname;

-- 7) Privilèges EXECUTE des fonctions métier accordés aux rôles publics.
select p.proname, pg_get_function_identity_arguments(p.oid) as arguments,
       r.rolname, has_function_privilege(r.rolname, p.oid, 'EXECUTE') as can_execute
from pg_proc p join pg_namespace n on n.oid = p.pronamespace
cross join pg_roles r
where n.nspname = 'public'
  and r.rolname in ('anon', 'authenticated', 'service_role')
  and (p.proname like 'tenant_%' or p.proname like 'central_%')
order by p.proname, r.rolname;

-- 8) Buckets Storage attendus.
select id, name, public, file_size_limit, allowed_mime_types
from storage.buckets
where id like '%tenant%' or id like '%corner69%'
order by id;

-- 9) Triggers sur les tables tenant/central.
select event_object_table, trigger_name, event_manipulation,
       action_timing, action_statement
from information_schema.triggers
where event_object_schema = 'public'
  and (event_object_table like 'tenant_%' or event_object_table like 'central_%')
order by event_object_table, trigger_name;

-- INTERPRÉTATION :
-- * Toute table attendue absente = bloquant.
-- * Une table métier sans RLS = bloquant jusqu'à audit/justification.
-- * Une fonction SECURITY DEFINER sans search_path verrouillé = revue manuelle bloquante.
-- * Un droit EXECUTE anon/authenticated inattendu = bloquant.
-- * Ce rapport n'atteste pas l'isolation réelle entre deux boutiques.
-- * Ne jamais mettre central_runtime_status à 'ready' sur la seule base de ce rapport.
