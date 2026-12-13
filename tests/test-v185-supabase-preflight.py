from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
checks = []
def check(name, condition):
    checks.append((name, bool(condition)))

sql = (ROOT / 'supabase/preflight/20261213_corner69_v185_readonly.sql').read_text()
schema = (ROOT / 'supabase/schema.sql').read_text()
readme = (ROOT / 'README.md').read_text()
recipe = (ROOT / 'docs/RECETTE-PREPRODUCTION-V185.md').read_text()
secrets = (ROOT / 'docs/SECRETS-SUPABASE-V185.md').read_text()

# Le préflight ne contient aucun ordre d'écriture/DDL.
forbidden = re.compile(r'\b(create|alter|drop|truncate|insert|update|delete|grant|revoke)\b', re.I)
check('préflight sans instruction DDL/DML/droits', not forbidden.search(sql))
check('préflight inspecte RLS', 'relrowsecurity' in sql and 'relforcerowsecurity' in sql)
check('préflight inspecte privilèges EXECUTE', 'has_function_privilege' in sql)
check('préflight inspecte Storage', 'storage.buckets' in sql)
check('schéma historique explicitement bloqué', 'NE PAS EXÉCUTER POUR INSTALLER Plug Design V185' in schema)
check('README avertit du schéma mono-boutique', 'ancien schéma mono-boutique' in readme)
check('recette prévoit tests d’isolation', "Refus d'accès croisé depuis une seconde boutique" in recipe)
check('inventaire secrets sans valeurs', 'SUPABASE_SERVICE_ROLE_KEY' in secrets and 'aucune valeur de secret' in secrets)

# Aucun identifiant de projet ou secret concret dans les fichiers publics de configuration.
for rel in ['docs/config.js', 'docs/tenant-config.js', 'docs/admin-config.js']:
    content = (ROOT / rel).read_text()
    check(f'{rel}: pas de ref Supabase active', not re.search(r'https://[a-z0-9-]+\.supabase\.co', content, re.I))

failed = [name for name, ok in checks if not ok]
for name, ok in checks:
    print(('PASS' if ok else 'FAIL') + ' — ' + name)
print(f'\n{len(checks)-len(failed)}/{len(checks)} contrôles réussis')
if failed:
    raise SystemExit(1)
