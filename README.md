# TP2_2227667

Application de bureau pour planifier le transport de marchandises. Elle permettra de gérer les commandes, les chauffeurs et les camions, puis de suivre les missions de transport.

## Fonctionnalités prévues

- Gérer les chauffeurs et les camions.
- Créer des commandes de transport avec les adresses de départ et d’arrivée.
- Ajouter des marchandises et leurs quantités à une commande.
- Suivre l’état des commandes et des missions.

## Fonctionnalités déjà réalisées

- Ouvrir une fenêtre PySide6 pour TranspoGest.
- Planifier une mission de démonstration avec le service de planification.
- Afficher les missions planifiées.
- Vérifier la disponibilité du chauffeur et du camion.
- Tester quelques règles de planification avec pytest.

## Architecture du projet

- `domain` : contient les classes métier et les règles de gestion.
- `application` : contient le service qui coordonne la planification.
- `infrastructure` : réservé à la sauvegarde des données, pas encore réalisée.
- `main.py` : contient la fenêtre PySide6 et la gestion des clics.
- `domain/mixins` : dossier prévu pour les comportements partagés; aucun mixin n’est utilisé actuellement.

## Installation et lancement

Le projet utilise Python et `uv`. Dans PowerShell, ouvrir le terminal à la racine du projet, puis exécuter :

```powershell
uv sync
$env:PYTHONPATH = "src"
uv run python main.py
```

Pour exécuter les tests :

```powershell
uv run python -m pytest
```
