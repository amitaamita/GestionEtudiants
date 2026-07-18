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
            break
        else:
            print("Choix invalide, réessayez.")

if __name__ == "__main__":
    main()