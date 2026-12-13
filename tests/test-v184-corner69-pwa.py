from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
docs = root / 'docs'
html = (docs / 'lancer.html').read_text()
manifest = json.loads((docs / 'manifest.webmanifest').read_text())
assert '<title>Plug Design — Découvrez, testez, lancez votre boutique</title>' in html
assert 'manifest.webmanifest' in html and 'service-worker.js' in html
assert 'shoptavitrine-hero.png' not in html and 'shoptavitrine-parcours-demo.png' not in html
assert manifest['name'] == 'Plug Design' and manifest['start_url'] == './lancer.html'
for icon in manifest['icons']:
    assert (docs / icon['src']).is_file(), icon['src']
for page in ('index.html','gestion.html','livreur.html','reglages.html'):
    assert (docs / page).is_file()
sw = (docs / 'service-worker.js').read_text()
assert 'plug-design-shell-v187' in sw
assert "'/rest/'" in sw and "'/auth/'" in sw
for f in ('config.js','tenant-config.js','admin-config.js'):
    txt = (docs / f).read_text()
    assert not __import__('re').search(r'https://[^\" ]+\.supabase\.co', txt)
print('PASS — marque Plug Design, manifest, icônes, service worker et configuration sans projet Supabase réel')
