import json

FICHIER_JSON = "taches.json"
taches = []


def sauvegarder_taches():
    with open(FICHIER_JSON, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)


def charger_taches():
    global taches
    try:
        with open(FICHIER_JSON, "r", encoding="utf-8") as f:
            donnees = json.load(f)
            if isinstance(donnees, list):
                taches = [
                    item if isinstance(item, dict) else {"titre": str(item), "terminee": False}
                    for item in donnees
                ]
            else:
                taches = []
    except (FileNotFoundError, json.JSONDecodeError):
        taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        print("Erreur : le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    sauvegarder_taches()
    print("Tâche ajoutée avec succès.")


def afficher_taches():
    if not taches:
        print("Aucune tâche pour le moment.")
        return False
    for i, t in enumerate(taches, start=1):
        etat = "Terminée" if t.get("terminee") else "À faire"
        print(f"{i}. [{etat}] {t['titre']}")
    return True


def rechercher_tache():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i, t in enumerate(taches, start=1):
        if mot in t["titre"].lower():
            etat = "Terminée" if t.get("terminee") else "À faire"
            print(f"{i}. [{etat}] {t['titre']}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")


def demander_numero_valide():
    if not afficher_taches():
        return None
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Numéro invalide.")
        return None
    index = int(saisie) - 1
    if index < 0 or index >= len(taches):
        print("Numéro de tâche inexistant.")
        return None
    return index


def supprimer_tache():
    index = demander_numero_valide()
    if index is None:
        return
    titre_tache = taches[index]["titre"]
    confirmation = input(f"Confirmer la suppression de « {titre_tache} » (o/n) ? ").strip().lower()
    if confirmation in ("o", "oui"):
        taches.pop(index)
        sauvegarder_taches()
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def marquer_terminee():
    index = demander_numero_valide()
    if index is None:
        return
    if taches[index].get("terminee"):
        print("Cette tâche est déjà marquée comme terminée.")
    else:
        taches[index]["terminee"] = True
        sauvegarder_taches()
        print("Tâche marquée comme terminée.")


def menu():
    charger_taches()
    print("Bienvenue dans l'application de gestion des tâches !")
    choix = ""
    while choix != "0":
        print("\n=== GESTION DES TÂCHES (V2) ===")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Rechercher une tâche")
        print("4. Supprimer une tâche")
        print("5. Marquer comme terminée")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            supprimer_tache()
        elif choix == "5":
            marquer_terminee()
        elif choix == "0":
            sauvegarder_taches()
            print("Au revoir !")
        else:
            print("Option invalide, réessayez.")


if __name__ == "__main__":
    menu()
