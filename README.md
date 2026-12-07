# SonarQube CI TP

Projet Python du TP5 : analyse de la qualité du code avec SonarQube Cloud et GitHub Actions.

## Lancer les tests

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=xml:coverage.xml
```

## Contenu

- `src/calculator.py` : opérations arithmétiques de base.
- `src/reporting.py` (branche `feature/rapport-commandes`) : frais de livraison, remise fidélité et résumé de commande.
- `tests/` : tests unitaires Pytest.
