# Gestionnaire de tâches

## Contexte du projet
Ce projet est un programme Python en ligne de commande permettant de gérer une liste de tâches personnelles. Il a été réalisé comme support de mise en pratique de Git et GitHub.

## Objectifs
- Ajouter des tâches avec un titre et une description facultative.
- Afficher la liste des tâches.
- Marquer une tâche comme terminée.
- Supprimer une tâche.
- Suivre les étapes du développement avec des commits Git.

## Fonctionnalités réalisées
1. Création et affichage de tâches.
2. Marquage d'une tâche comme terminée.
3. Suppression d'une tâche.
4. Vérification des saisies et gestion des erreurs.
5. Tests automatiques des fonctions principales.

## Technologies utilisées
- Python 3
- Git
- GitHub
- `unittest` (bibliothèque standard Python)

## Arborescence
```text
Gestionnaire-de-taches/
├── main.py
├── tache.py
├── gestionnaire.py
├── README.md
├── .gitignore
└── tests/
    └── test_gestionnaire.py
```

## Installation et lancement
Aucune dépendance externe n'est nécessaire. Depuis le dossier du projet :

```bash
python main.py
```

Sur certains systèmes, utiliser `python3 main.py`.

## Lancer les tests

```bash
python -m unittest discover -s tests -v
```

## Utilisation
- `1` : ajouter une tâche ;
- `2` : afficher les tâches ;
- `3` : terminer une tâche ;
- `4` : supprimer une tâche ;
- `0` : quitter.

## Suivi du développement avec Git
L'historique du dépôt présente les étapes successives : initialisation et documentation, création du modèle de tâche, ajout du gestionnaire, création de l'interface, puis ajout des tests.
