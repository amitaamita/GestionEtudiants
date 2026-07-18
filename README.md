🎓 GestionEtudiants - Version Develop
Application PROFESSIONNELLE de gestion des étudiants développée en Python par TechSolution Sénégal.

Ce projet a été réalisé dans le but de démontrer la maîtrise du développement Python orienté objet (POO) ainsi que l'utilisation d'un workflow Git professionnel (branches, fusion, résolution de conflits, Pull Requests).

 Fonctionnalités
L'application permet de gérer intégralement le parc étudiant via un menu interactif en console :

 Ajouter un nouvel étudiant (Matricule, Nom, Prénom, Âge, Classe, Moyenne).
 Afficher la liste complète des étudiants inscrits.
 Modifier les informations d'un étudiant existant.
 Supprimer un étudiant du registre.
 Rechercher un étudiant spécifique à partir de son matricule.
 Statistiques : Afficher le nombre total d'étudiants, la moyenne générale, la meilleure et la plus faible moyenne.
🛠️ Technologies utilisées
Langage : Python 3
Gestion de version : Git
Hébergement / Collaboration : GitHub

 Structure du projet
GestionEtudiants│├── main.py              # Point d'entrée, affichage du menu principal├── etudiant.py          # Classe Etudiant (Modèle de données)├── utils.py             # Fonctions CRUD et statistiques├── README.md            # Documentation du projet├── .gitignore           # Fichiers ignorés par Git├── requirements.txt     # Dépendances du projet│└── data/    └── etudiants.txt    # (Fichier prévu pour un stockage futur)
 Installation et Exécution
Prérequis
Assurez-vous d'avoir Python 3 installé sur votre machine.

Lancer l'application
Clonez ce dépôt sur votre machine locale :
bash

git clone https://github.com/amitaamita/GestionEtudiants.git
Accédez au dossier du projet :

cd GestionEtudiants

Lancez le programme 

python main.py