"""Interface en ligne de commande du gestionnaire de tâches."""

from gestionnaire import GestionnaireTaches


def afficher_menu():
    print("\n=== GESTIONNAIRE DE TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Terminer une tâche")
    print("4. Supprimer une tâche")
    print("0. Quitter")


def lancer():
    gestionnaire = GestionnaireTaches()

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        try:
            if choix == "1":
                titre = input("Titre : ")
                description = input("Description (facultative) : ")
                gestionnaire.ajouter(titre, description)
                print("Tâche ajoutée.")
            elif choix == "2":
                taches = gestionnaire.afficher()
                if not taches:
                    print("Aucune tâche pour le moment.")
                for numero, tache in enumerate(taches, start=1):
                    print(f"{numero}. {tache}")
            elif choix == "3":
                numero = int(input("Numéro de la tâche terminée : "))
                gestionnaire.terminer(numero)
                print("Tâche marquée comme terminée.")
            elif choix == "4":
                numero = int(input("Numéro de la tâche à supprimer : "))
                gestionnaire.supprimer(numero)
                print("Tâche supprimée.")
            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Choix invalide.")
        except (ValueError, IndexError) as erreur:
            print(f"Erreur : {erreur}")


if __name__ == "__main__":
    lancer()
