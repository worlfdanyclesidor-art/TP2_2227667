# Maquettes de l’application TranspoGest

Ces maquettes présentent l’interface prévue pour l’application de gestion du transport de marchandises. La fenêtre d’accueil est déjà réalisée. Les autres écrans représentent les fonctionnalités prévues.

## Fenêtre actuelle — Accueil TranspoGest

```text
+----------------------------------------------+
| TranspoGest                                  |
+----------------------------------------------+
| Bienvenue dans TranspoGest                  |
|                                              |
| [Voir les missions]                         |
| [Ajouter une mission test]                 |
+----------------------------------------------+
```

- « Voir les missions » affiche la liste des missions planifiées.
- « Ajouter une mission test » ajoute une mission de démonstration à la liste.
- Les missions sont conservées en mémoire pendant l’exécution de l’application.

## Écran prévu — Liste des missions

```text
+--------------------------------------------------------------------------+
| TranspoGest                                      [Commandes] [Missions]  |
+--------------------------------------------------------------------------+
| Rechercher : [________________]  Statut : [Tous v]  Date : [Toutes v]   |
+--------------------------------------------------------------------------+
| Mission | Commande | Départ       | Arrivée      | Chauffeur | Camion   |
|---------|----------|--------------|--------------|-----------|----------|
| M-101   | C-204    | Montréal     | Québec       | Alex      | TR-10    |
| M-102   | C-205    | Drummondville| Montréal     | Sam       | TR-12    |
+--------------------------------------------------------------------------+
| [Voir le détail] [Modifier] [Annuler la mission]        [Actualiser]   |
+--------------------------------------------------------------------------+
```

Cet écran permettra de consulter et de suivre les missions.

## Écran prévu — Créer une commande de transport

```text
+--------------------------------------------------------------+
| Nouvelle commande                                            |
+--------------------------------------------------------------+
| Client :                  [Choisir un client              v] |
| Adresse de départ :       [                              ] |
| Adresse d’arrivée :       [                              ] |
| Date souhaitée :          [AAAA-MM-JJ                    ] |
| Marchandises :            [Ajouter une marchandise       ] |
| Quantité :                [                              ] |
|                                                              |
|                         [Annuler] [Enregistrer]               |
+--------------------------------------------------------------+
```

Cet écran permettra de créer une commande et d’y ajouter des marchandises.

## Écran prévu — Chauffeurs et camions

```text
+------------------------------------------------------------------+
| Ressources                               [+ Chauffeur] [+ Camion] |
+------------------------------------------------------------------+
| Chauffeurs                     | Camions                         |
| Nom   | Permis | Disponible    | Immatriculation | Capacité kg   |
| Alex  | VALIDE | Oui           | TR-10           | 12 000        |
| Sam   | VALIDE | Oui           | TR-12           | 8 000         |
+------------------------------------------------------------------+
```

Cet écran permettra de consulter les chauffeurs et les camions disponibles.