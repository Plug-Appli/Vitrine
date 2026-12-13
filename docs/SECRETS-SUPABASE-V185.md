# Plug Design V185 — inventaire des secrets serveur

Cet inventaire est établi à partir des lectures `Deno.env.get()` du code livré. Il sert à préparer un environnement de préproduction dédié. Il ne contient aucune valeur de secret.

## Variables communes

| Variable | Utilisation | Conservation |
|---|---|---|
| `SUPABASE_URL` | URL du projet | Secret/configuration Edge Functions |
| `SUPABASE_SERVICE_ROLE_KEY` | Accès privilégié serveur | Secret Edge Functions uniquement |
| `ADMIN_ORIGIN` | Origine autorisée pour les interfaces d'administration | Secret/configuration Edge Functions |

## Variables par fonction

| Edge Function | Variables spécifiques |
|---|---|
| `admin-abonnements` | `ADMIN_USER_IDS` |
| `admin-boutiques` | `ADMIN_USER_IDS` |
| `boutique-resolve` | aucune |
| `notify` | `TELEGRAM_CHAT`, `TELEGRAM_TOKEN` |
| `platform-billing` | `STRIPE_SECRET_KEY` |
| `platform-signup` | aucune |
| `stripe-webhook` | `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET` |
| `telegram-link` | `TELEGRAM_SHARED_TOKEN`, `TELEGRAM_WEBHOOK_SECRET` |
| `telegram-router` | aucune variable lue directement dans `index.ts` |
| `tenant-business-api` | `PLATFORM_ENCRYPTION_KEY`, `TELEGRAM_SHARED_BOT_USERNAME`, `TELEGRAM_SHARED_TOKEN` |
| `tenant-courier-api` | `COURIER_SECRET_PEPPER` |
| `tenant-media-api` | aucune |
| `tenant-owner-accept` | aucune |
| `tenant-storefront-api` | `COURIER_SECRET_PEPPER` |

## Règles impératives

- Ne jamais ajouter une clé `service_role`, un secret Stripe, un jeton Telegram ou un pepper dans `docs/`, le HTML, le JavaScript navigateur ou un fichier de configuration commité.
- Générer des valeurs distinctes et robustes pour `PLATFORM_ENCRYPTION_KEY` et `COURIER_SECRET_PEPPER` ; ne pas réutiliser un mot de passe.
- Ne configurer Stripe et Telegram que si ces fonctions sont activées et testées dans l'environnement de préproduction.
- Limiter `ADMIN_USER_IDS` aux identifiants Auth réellement autorisés.
- Configurer les secrets par environnement ; ne jamais recopier ceux de la production dans une préproduction non maîtrisée.
- Le tableau ci-dessus reflète les accès directs à `Deno.env` dans les fichiers `index.ts`. Vérifier aussi les imports et modules auxiliaires avant déploiement.
