# Plug Design V185 — préparation de la validation Supabase

- Ajout d'un préflight SQL strictement en lecture seule pour inventorier les tables centrales/tenant, RLS, politiques, fonctions, privilèges, triggers et buckets Storage.
- Ajout d'un inventaire des secrets attendus par Edge Function, sans aucune valeur sensible.
- Ajout d'une recette de préproduction avec portes de validation explicites avant activation du runtime et avant production.
- Clarification du risque de confusion entre `supabase/schema.sql` (ancien schéma mono-boutique) et le modèle SaaS multi-boutique `tenant_*` : ne pas exécuter le schéma historique comme installation du SaaS.
- Aucun identifiant de projet Supabase ni secret réel ajouté.
- Aucun déploiement Supabase ni test live effectué dans cette version : un projet de préproduction et des comptes dédiés sont nécessaires.
