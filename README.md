# Exemple TDD: mot de passe sans chiffre refusé

## Règle métier
Un mot de passe est **refusé** s'il ne contient **aucun chiffre**.

## Étapes TDD
1. **Red**: écrire un test qui échoue
   - `test_password_without_digit_is_rejected`
2. **Green**: écrire le code minimal
   - `is_password_valid(password)` retourne `True` seulement s'il y a un chiffre
3. **Refactor**: garder le code simple et lisible

## Lancer les tests
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## CI/CD (GitHub Actions)
- CI: `.github/workflows/ci.yml`
  - Déclenché sur chaque `push` et `pull_request`
  - Exécute les tests sur Python 3.11, 3.12, 3.13
- CD: `.github/workflows/cd.yml`
  - Déclenché quand tu pousses un tag `v*` (ex: `v1.0.0`)
  - Relance les tests puis crée une GitHub Release avec un `.zip`

## Déclencher la CD
```bash
git tag v1.0.0
git push origin v1.0.0
```
