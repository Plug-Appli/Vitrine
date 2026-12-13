# Plug Design V185 — recette de préproduction

**But :** valider une boutique réelle de test sans exposer de données ni activer la production.

## Porte 0 — projet isolé
- [ ] Projet Supabase dédié à Plug Design, distinct de tout autre projet.
- [ ] Sauvegarde/point de restauration disponible.
- [ ] Domaine de préproduction et CORS limités aux origines nécessaires.
- [ ] Aucun secret de production réutilisé.

## Porte 1 — base de données
- [ ] Inventaire des migrations déjà appliquées exporté depuis `supabase_migrations.schema_migrations`.
- [ ] Chaîne historique complète reconstituée et revue ; ne pas supposer que le dossier livré est exhaustif.
- [ ] Écarts entre schéma attendu et schéma réel documentés.
- [ ] Script `supabase/preflight/20261213_corner69_v185_readonly.sql` exécuté et rapport archivé.
- [ ] RLS activée sur toutes les tables métier ; privilèges `anon`/`authenticated` contrôlés.
- [ ] Fonctions `SECURITY DEFINER` revues : `search_path`, validation des paramètres, droits EXECUTE.
- [ ] Tests SQL d'isolation entre deux boutiques rejoués.

## Porte 2 — Edge Functions
- [ ] Inventaire des 14 fonctions vérifié.
- [ ] Variables nécessaires configurées selon `docs/SECRETS-SUPABASE-V185.md`.
- [ ] Vérification JWT activée pour les fonctions qui l'exigent.
- [ ] Webhooks Stripe/Telegram vérifiés par signature/secret et testés contre rejeu.
- [ ] Journaux contrôlés : aucune clé, donnée personnelle ou jeton sensible exposé.

## Porte 3 — parcours fonctionnels
- [ ] Création d'une boutique de test.
- [ ] Invitation et acceptation du compte propriétaire.
- [ ] Refus d'accès pour un utilisateur non membre.
- [ ] Refus d'accès croisé depuis une seconde boutique.
- [ ] Ajout, modification et désactivation d'un produit.
- [ ] Commande client créée ; prix, frais, stock et total recalculés côté serveur.
- [ ] Changement de statut côté commerçant et suivi côté client.
- [ ] Affectation d'un livreur, session et clôture de livraison.
- [ ] Médias : téléversement, lecture et suppression dans le seul dossier de la boutique.
- [ ] Notifications : succès, échec, doublon et absence de secret côté navigateur.

## Porte 4 — appareils et exploitation
- [ ] iPhone Safari : installation PWA, navigation, reprise après fermeture.
- [ ] Android Chrome : installation PWA et parcours équivalent.
- [ ] Notifications push distantes testées application fermée ; le cache PWA seul ne vaut pas preuve.
- [ ] Contrôle des sauvegardes, alertes, quotas, journaux et procédure de retour arrière.
- [ ] Mentions légales, identité de l'éditeur, coordonnées et tarifs confirmés.

## Décision de sortie

- [ ] **GO préproduction** signé après réussite de toutes les portes bloquantes.
- [ ] **GO production** séparé, après recette métier, sécurité, appareils et validation juridique.

Ne jamais déclarer le runtime `ready` tant que les portes 0 à 3 ne sont pas validées. Une exécution du préflight SQL seule n'est pas une validation de sécurité.
