taches = [
    {"id": 1, "titre": "Devoir Python", "description": "Exercices 1 a 5",
        "echeance": "10/11/2026", "priorite": 2, "terminee": False},
    {"id": 2, "titre": "Reunion de projet", "description": "Avec le groupe",
        "echeance": "12/11/2026", "priorite": 1, "terminee": False},
    {"id": 3, "titre": "Ranger la chambre", "description": "Bureau et armoire",
        "echeance": "15/11/2026", "priorite": 3, "terminee": True},
]

niveaux = {1: "haute", 2: "moyenne", 3: "basse"}


def saisir_texte(msg):
    while True:
        t = input(msg).strip()
        if t != "":
            return t
        print("Erreur : champ vide")


def saisir_entier(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Erreur : entrez un nombre")


def saisir_priorite(msg):
    while True:
        p = saisir_entier(msg)
        if 1 <= p <= 3:
            return p
        print("Erreur : priorite entre 1 et 3")


def nouvel_id():
    if len(taches) == 0:
        return 1
    return max(t["id"] for t in taches) + 1


def chercher_id(i):
    for t in taches:
        if t["id"] == i:
            return t
    return None


def afficher_liste(liste):
    if len(liste) == 0:
        print("Aucune tache")
        return
    for t in liste:
        etat = "terminee" if t["terminee"] else "a faire"
        print(t["id"], "|", t["titre"], "|", t["description"], "|",
              t["echeance"], "|", niveaux[t["priorite"]], "|", etat)


def ajouter():
    titre = saisir_texte("Titre : ")
    description = saisir_texte("Description : ")
    echeance = saisir_texte("Echeance (jj/mm/aaaa) : ")
    priorite = saisir_priorite("Priorite (1 haute, 2 moyenne, 3 basse) : ")
    tache = {"id": nouvel_id(), "titre": titre, "description": description,
             "echeance": echeance, "priorite": priorite, "terminee": False}
    taches.append(tache)
    print("Tache ajoutee, id =", tache["id"])


def afficher():
    triees = []
    for p in (1, 2, 3):
        for t in taches:
            if t["priorite"] == p:
                triees.append(t)
    afficher_liste(triees)


def rechercher():
    mot = saisir_texte("Mot a chercher : ").lower()
    trouvees = []
    for t in taches:
        if mot in t["titre"].lower() or mot in t["description"].lower():
            trouvees.append(t)
    afficher_liste(trouvees)


def modifier():
    i = saisir_entier("Id de la tache a modifier : ")
    tache = chercher_id(i)
    if tache is None:
        print("Erreur : id introuvable")
        return
    print("Appuyez sur Entree pour garder l'ancienne valeur")
    titre = input("Nouveau titre (" + tache["titre"] + ") : ").strip()
    description = input("Nouvelle description (" + tache["description"] + ") : ").strip()
    echeance = input("Nouvelle echeance (" + tache["echeance"] + ") : ").strip()
    if titre != "":
        tache["titre"] = titre
    if description != "":
        tache["description"] = description
    if echeance != "":
        tache["echeance"] = echeance
    while True:
        p = input("Nouvelle priorite (" + str(tache["priorite"]) + ") : ").strip()
        if p == "":
            break
        try:
            p = int(p)
            if 1 <= p <= 3:
                tache["priorite"] = p
                break
            print("Erreur : priorite entre 1 et 3")
        except ValueError:
            print("Erreur : entrez un nombre")
    print("Tache modifiee")


def supprimer():
    i = saisir_entier("Id de la tache a supprimer : ")
    tache = chercher_id(i)
    if tache is None:
        print("Erreur : id introuvable")
        return
    reponse = input("Supprimer '" + tache["titre"] + "' ? (o/n) : ").strip().lower()
    if reponse == "o":
        taches.remove(tache)
        print("Tache supprimee")
    else:
        print("Suppression annulee")


def terminer():
    i = saisir_entier("Id de la tache : ")
    tache = chercher_id(i)
    if tache is None:
        print("Erreur : id introuvable")
        return
    if tache["terminee"]:
        reponse = input("Deja terminee. Remettre a faire ? (o/n) : ").strip().lower()
        if reponse == "o":
            tache["terminee"] = False
            print("Tache remise a faire")
        else:
            print("Aucun changement")
    else:
        tache["terminee"] = True
        print("Tache terminee")


def menu():
    print()
    print("===== GESTION DES TACHES =====")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Marquer une tache comme terminee")
    print("6. Supprimer une tache")
    print("0. Quitter")


def main():
    while True:
        menu()
        choix = saisir_entier("Votre choix : ")
        if choix == 1:
            ajouter()
        elif choix == 2:
            afficher()
        elif choix == 3:
            rechercher()
        elif choix == 4:
            modifier()
        elif choix == 5:
            terminer()
        elif choix == 6:
            supprimer()
        elif choix == 0:
            print("Au revoir")
            break
        else:
            print("Erreur : choix invalide")


if __name__ == "__main__":
    main()
