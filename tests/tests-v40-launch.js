/* Contrôle de non-régression de la page de lancement SaaS Plug Design. */
const fs = require('fs');
const assert = require('assert');
const html = fs.readFileSync('docs/lancer.html', 'utf8');
assert.ok(html.includes('<title>Plug Design — Découvrez, testez, lancez votre boutique</title>'));
assert.ok(html.includes('Créer ma boutique de démonstration'));
assert.ok(html.includes('Essentiel'));
assert.ok(html.includes('Pack complet'));
assert.ok(html.includes('Plug Design'));
assert.ok(html.includes('manifest.webmanifest'));
assert.ok(html.includes('service-worker.js'));
assert.ok(!html.includes('shoptavitrine-hero.png'));
assert.ok(!html.includes('shoptavitrine-parcours-demo.png'));
console.log('PASS — page de lancement Plug Design, offres, démonstration et PWA');
