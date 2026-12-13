from pathlib import Path
import json, re
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
checks=[]
def check(name, ok):
    checks.append((name, bool(ok)))
manifest=json.loads((DOCS/'manifest.webmanifest').read_text())
check('manifest name Plug Design', manifest.get('name')=='Plug Design' and manifest.get('short_name')=='Plug Design')
for name in ['plug-design-32.png','plug-design-192.png','plug-design-512.png','plug-design-apple.png']:
    check(f'logo asset {name}', (DOCS/'logo'/name).is_file() and (DOCS/'logo'/name).stat().st_size>1000)
for page in ['lancer.html','index.html','admin.html','inscription.html','gestion.html','reglages.html','livreur.html','confidentialite.html']:
    s=(DOCS/page).read_text()
    check(f'{page} Plug Design branding', 'Plug Design' in s)
    check(f'{page} no old brand', 'CORNER69' not in s and 'ShopTaVitrine' not in s and 'shoptavitrine' not in s)
check('launcher uses supplied logo', 'src="logo/plug-design-192.png"' in (DOCS/'lancer.html').read_text())
check('service worker cache bumped', 'plug-design-shell-v187' in (DOCS/'service-worker.js').read_text())
check('service worker precaches logo', './logo/plug-design-512.png' in (DOCS/'service-worker.js').read_text())
check('no obsolete ShopTaVitrine logo asset', not (DOCS/'logo'/'shoptavitrine-logo.jpg').exists())
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(('PASS' if ok else 'FAIL')+' — '+n)
print(f'\n{len(checks)-len(failed)}/{len(checks)} checks passed')
raise SystemExit(bool(failed))
