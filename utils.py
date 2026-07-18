from etudiant import Etudiant

# Notre "base de données" en mémoire
etudiants = []

def ajouter_etudiant():
    print("\n--- Ajout d'un étudiant ---")
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    classe = input("Classe : ")
    moyenne = float(input("Moyenne : "))
    
    etu = Etudiant(matricule, nom, prenom, age, classe, moyenne)
    etudiants.append(etu)
    print("Étudiant ajouté avec succès !")

def afficher_etudiants():
    print("\n--- Liste des étudiants ---")
    if not etudiants:
        print("Aucun étudiant enregistré.")
    else:
        for etu in etudiants:
            print(etu)

def modifier_etudiant():
    matricule = input("\nEntrez le matricule de l'étudiant à modifier : ")
    for etu in etudiants:
        if etu.matricule == matricule:
            etu.nom = input(f"Nouveau nom ({etu.nom}) : ") or etu.nom
            etu.prenom = input(f"Nouveau prénom ({etu.prenom}) : ") or etu.prenom
            etu.moyenne = float(input(f"Nouvelle moyenne ({etu.moyenne}) : ") or etu.moyenne)
            print("Modification réussie !")
            return
    print("Étudiant introuvable.")

def supprimer_etudiant():
    matricule = input("\nEntrez le matricule de l'étudiant à supprimer : ")
    for i, etu in enumerate(etudiants):
        if etu.matricule == matricule:
            etudiants.pop(i)
            print("Étudiant supprimé !")
            return
    print("Étudiant introuvable.")

def afficher_statistiques():
    print("\n--- Statistiques ---")
    if not etudiants:
        print("Aucune donnée disponible.")
        return
    
    total = len(etudiants)
    moyennes = [etu.moyenne for etu in etudiants]
    moyenne_gen = sum(moyennes) / total
    meilleure = max(moyennes)
    plus_faible = min(moyennes)
    
    print(f"Nombre total d'étudiants : {total}")
    print(f"Moyenne générale : {moyenne_gen:.2f}")
    print(f"Meilleure moyenne : {meilleure}")
    print(f"Plus faible moyenne : {plus_faible}")

def rechercher_etudiant():
    matricule = input("\nEntrez le matricule à rechercher : ")
    for etu in etudiants:
        if etu.matricule == matricule:
            print("Étudiant trouvé :")
            print(etu)
            return
    print("Aucun étudiant trouvé avec ce matricule.")