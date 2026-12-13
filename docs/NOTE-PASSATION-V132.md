# NOTE DE PASSATION V132
- Règle : on renomme le texte affiché, jamais les identifiants. `var Plug Design = {…}` (config.js) et `window.Plug Design` sont du code.
- Règle de vocabulaire : un commerçant ne doit jamais lire Supabase, SQL, runtime, secret, moteur central. Le test V132 le contrôle sur les fichiers de l'interface.
- À faire plus tard : renommer aussi les textes des Edge Functions et la documentation `.md`, et décider si les identifiants internes doivent un jour migrer (cela casserait les données locales et les liens existants).
