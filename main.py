taches = []

def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")

def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i, t in enumerate(taches, start=1):
            print(f"{i}. {t}")

def rechercher_tache():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i, t in enumerate(taches, start=1):
        if mot in t.lower():
            print(f"{i}. {t}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")

def modifier_tache():
    afficher_taches()
    if len(taches) > 0:
        num = input("Numéro de la tâche à modifier : ")
        if num.isdigit() and 1 <= int(num) <= len(taches):
            nouveau = input("Nouveau titre : ").strip()
            if nouveau == "":
                print("Erreur : le titre ne peut pas être vide.")
            else:
                taches[int(num) - 1] = nouveau
                print("Tâche modifiée.")
        else:
            print("Numéro invalide.")

def supprimer_tache():
    afficher_taches()
    if len(taches) > 0:
        num = input("Numéro de la tâche à supprimer : ")
        if num.isdigit() and 1 <= int(num) <= len(taches):
            taches.pop(int(num) - 1)
            print("Tâche supprimée.")
        else:
            print("Numéro invalide.")

print("Bienvenue dans l'application de gestion des tâches !")

choix = ""
while choix != "0":
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter   2. Afficher   3. Rechercher   4. Modifier   0. Quitter")
    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Option invalide, réessayez.")