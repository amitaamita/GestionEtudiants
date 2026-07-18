# Version 1.1 - Mise à jour finale avant la PR
from utils import ajouter_etudiant, afficher_etudiants, modifier_etudiant, supprimer_etudiant

def afficher_menu():
    print("\n==============================")
    print("    GESTION DES ETUDIANTS")
    print("==============================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Modifier un étudiant")
    print("4. Supprimer un étudiant")
    print("5. Quitter")
    # Dans afficher_menu(), ajoutez :
    print("6. Afficher les statistiques")
    print("7. Rechercher un étudiant")
    print("==============================")

def main():
    while True:
        afficher_menu()
        
        choix = input("Votre choix : ")
        
        if choix == '1':
            ajouter_etudiant()
        elif choix == '2':
            afficher_etudiants()
        elif choix == '3':
            modifier_etudiant()
        elif choix == '4':
            supprimer_etudiant()
        elif choix == '5':

            print("Au revoir !")
        elif choix == '6':
            from utils import afficher_statistiques
            afficher_statistiques()
        elif choix == '7':
            from utils import rechercher_etudiant
            rechercher_etudiant()
        else:
            print("Choix invalide, réessayez.")

if __name__ == "__main__":
    main()