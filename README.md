# Plug Design — édition SaaS complète (V187 — contrôle pré-dépôt Plug Design)

Cette archive réunit l'application Plug Design et les modules SaaS repris de la base `saas-main` : vitrine client, console commerçant, espace livreur, réglages, inscription et création de boutique, résolution centrale des boutiques, console d'administration, abonnements, rendez-vous, médias, avis, parrainage, notifications Telegram, suivi GPS et fonctions métier.

## Démarrer en local

Depuis le dossier du projet :

```bash
python3 -m http.server 8000 --directory docs
```

Puis ouvrir `http://localhost:8000/lancer.html`.

## Publication GitHub Pages

- Déposer le contenu du dossier `docs/` à la racine du dossier de publication GitHub Pages.
- Dans Settings → Pages, choisir `Deploy from a branch`, la branche `main` et le dossier `/docs`.
- La page de lancement Plug Design est `https://<votre-site>/lancer.html`. La page `index.html` reste la vitrine de démonstration client ; elle n'est pas la page de lancement.
- Aucun fichier `CNAME` n'est fourni : ne configurez pas l'ancien domaine ShopTaVitrine. Ajoutez le nouveau domaine uniquement après l'avoir choisi et configuré dans GitHub Pages et chez le fournisseur DNS.

- Mode local : aucune connexion Supabase n'est requise ; les données de démonstration restent dans le navigateur.
- Accès de démonstration : commerçant/réglages `corner69`, livreur `1234`.
- Ces codes sont publics et réservés aux essais. Ne pas les utiliser en production.

## Supabase : configuration vierge

Les fichiers `docs/config.js`, `docs/tenant-config.js` et `docs/admin-config.js` ne contiennent aucun identifiant de projet réel. Les exemples sont dans `docs/tenant-config.example.js` et `docs/admin-config.example.js`.

Pour préparer un nouveau projet, lire dans cet ordre :

1. `INSTALLATION-SUPABASE-V44.md`
2. `docs/PREPARATION-SERVEUR.md`
3. `docs/SECURITE-ISOLATION-V164.md`
4. `docs/CHAPITRES-OUVERTS.md`

**Important :** le dépôt ne contient pas l'historique complet de toutes les migrations SQL intermédiaires. Le fichier `supabase/schema.sql` est un ancien schéma mono-boutique et ne doit surtout pas être exécuté pour installer le SaaS V185. Ne pas appliquer les migrations de cette archive sur une base vierge ou de production en supposant qu'elles suffisent. Reconstituer et valider la chaîne dans une préproduction dédiée. V185 a ajouté un préflight SQL en lecture seule, un inventaire des secrets et une recette ; V186 apporte la nouvelle identité Plug Design ; V187 corrige les contrôles de non-régression et retire le domaine hérité : voir `docs/RECETTE-PREPRODUCTION-V185.md`, `docs/SECRETS-SUPABASE-V185.md` et `supabase/preflight/20261213_corner69_v185_readonly.sql`.

## PWA et notifications

Le manifeste PWA, les icônes Plug Design et le service worker servent à l'installation et au cache de l'interface. Ils ne constituent pas à eux seuls un service de notifications push à distance. Les notifications commerciales nécessitent le backend, les secrets et la recette décrits dans la documentation serveur.

## Avant toute commercialisation

- Compléter les coordonnées juridiques et de contact de l'éditeur dans les pages légales et les conditions d'inscription.
- Vérifier les prix, les formules et les conditions commerciales affichés sur `lancer.html`.
- Déployer les Edge Functions et les migrations validées sur un nouveau projet Supabase.
- Tester les comptes propriétaires, les refus d'accès, les commandes, les paiements, les notifications, les médias et les parcours livreurs en préproduction.
- Ne jamais placer de clé `service_role`, secret Stripe, jeton Telegram ou secret webhook dans `docs/`.

## Structure

- `docs/` : application web et pages déployables sur GitHub Pages ou un hébergement statique.
- `supabase/migrations/` : migrations présentes dans cette archive (non exhaustives pour une base vierge).
- `supabase/preflight/` : diagnostic SQL V185 strictement en lecture seule.
- `supabase/functions/` : Edge Functions.
- `tests/` : tests statiques et tests de contrats métier.
