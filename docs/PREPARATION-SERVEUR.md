# Plug Design — Préparation du branchement serveur (sans activation)

## État volontaire de cette archive

Cette version reste une démonstration locale. `docs/config.js` doit conserver `URL_BASE = ""` et `CLE_PUBLIQUE = ""`. Dans cet état, `Plug Design_EN_LIGNE` reste faux : aucune connexion Supabase n'est activée par la configuration.

Ne renseignez pas ces valeurs pour une présentation client. Le branchement sera une opération distincte, après validation des migrations, des politiques RLS, des fonctions RPC/Edge Functions et des tests de sécurité.

## Préparation de l'environnement futur

À préparer dans le tableau de bord Supabase, sans copier de secrets dans le dépôt :

- un projet Supabase dédié à l'environnement de test ;
- l'URL du projet ;
- la clé publique `publishable` destinée au navigateur ;
- la clé `secret` / `service_role`, conservée exclusivement dans les secrets serveur ;
- le jeton Telegram, conservé exclusivement dans les secrets Edge Functions ;
- les domaines autorisés, politiques CORS et URL de retour nécessaires ;
- un jeu de données fictives, séparé de toute donnée client réelle.

## Ordre obligatoire avant activation

1. Ne pas utiliser `supabase/schema.sql` pour installer le SaaS : ce fichier est un schéma historique mono-boutique. Auditer la chaîne de migrations multi-tenant `tenant_*` et reconstituer les migrations manquantes avant toute installation.
2. Vérifier les politiques RLS, les privilèges et l'isolation entre clients, commerçants, agents et livreurs ; rejouer les tests croisés sur deux boutiques.
3. Déplacer toutes les opérations privilégiées dans des fonctions serveur/RPC avec validation stricte, autorisation et journalisation.
4. Déployer les Edge Functions et stocker les secrets dans Supabase ; ne jamais les intégrer au JavaScript public.
5. Tester les webhooks avec signature, idempotence, erreurs, rejeu et événements en double.
6. Brancher un prestataire de paiement en environnement test uniquement ; vérifier le retour serveur avant toute évolution de commande.
7. Tester les parcours sur plusieurs comptes et appareils, puis effectuer une recette iPhone/Safari.
8. Seulement après validation, renseigner l'URL et la clé publique dans `docs/config.js`.

## Contrôles V185

Consulter `docs/RECETTE-PREPRODUCTION-V185.md`, `docs/SECRETS-SUPABASE-V185.md` et exécuter le rapport en lecture seule `supabase/preflight/20261213_corner69_v185_readonly.sql` sur une préproduction dédiée.

## Variables de configuration

| Variable | Où la conserver | Valeur actuelle |
|---|---|---|
| `URL_BASE` | `docs/config.js` | vide |
| `CLE_PUBLIQUE` | `docs/config.js` | vide |
| `SUPABASE_SERVICE_ROLE_KEY` | Secret Edge Function uniquement | non configurée |
| `TELEGRAM_TOKEN` | Secret Edge Function uniquement | non configuré |
| `TELEGRAM_CHAT` | Secret serveur facultatif | non configuré |

## Limites à ne pas masquer

- `localStorage` est propre au navigateur et à l'origine : ce n'est pas une synchronisation.
- Les mots de passe et codes de démonstration sont publics et ne constituent pas une authentification.
- La présence de tables ou de fonctions SQL ne prouve pas qu'elles sont correctement sécurisées ni testées en production.
- La vérification d'identité, le paiement par carte et les notifications ne doivent pas être présentés comme opérationnels avant recette bout en bout.

## Démonstration locale

Depuis le dossier `docs`, servir les fichiers en HTTP (par exemple `python3 -m http.server 8000`) puis ouvrir `/lancer.html`. Éviter `file://`, qui peut empêcher certains comportements du navigateur. Les espaces client, commerçant, livreur et réglages doivent être testés dans le même navigateur pour partager les données de démonstration.
