from bataille import Carte, Paquet, Joueur, Partie


def lancer_tests():
    # 1. Génération du paquet de 52 cartes
    p = Paquet()
    assert len(p.cartes) == 52, "Erreur : pas 52 cartes"
    uniques = {(c.valeur, c.couleur) for c in p.cartes}
    assert len(uniques) == 52, "Erreur : il y a des doublons"
    print("[OK] Test 1 : Paquet de 52 cartes uniques généré.")

    # 2. Distribution des cartes
    p.melanger()
    m1, m2 = p.distribuer()
    assert len(m1) == 26 and len(m2) == 26, "Erreur : distribution inégale"
    print("[OK] Test 2 : Distribution équitable (26 cartes chacun).")

    # 3. Comparaison de deux cartes
    assert Carte(13, "pique") > Carte(4, "cœur"), "Erreur comparaison >"
    assert Carte(8, "trèfle") == Carte(8, "carreau"), "Erreur comparaison =="
    print("[OK] Test 3 : Comparaison des cartes fonctionnelle.")

    # 4. Gestion d'une égalité (Bataille)
    partie = Partie("J1", "J2")
    partie.j1.recevoir_cartes([Carte(10, "pique"), Carte(2, "pique"), Carte(13, "pique")])
    partie.j2.recevoir_cartes([Carte(10, "cœur"), Carte(3, "cœur"), Carte(5, "cœur")])
    partie.jouer_tour(afficher=False)
    assert len(partie.j1.main) == 6 and len(partie.j2.main) == 0, "Erreur gestion bataille"
    print("[OK] Test 4 : Égalité gérée (le gagnant récupère les 6 cartes).")

    # 5. Conservation du nombre total de cartes (toujours 52)
    partie_test = Partie("Alice", "Bob")
    partie_test.preparer_jeu()
    while partie_test.j1.a_des_cartes() and partie_test.j2.a_des_cartes() and partie_test.tour < 3000:
        partie_test.jouer_tour(afficher=False)
        total = len(partie_test.j1.main) + len(partie_test.j2.main)
        assert total == 52, f"Erreur : nombre de cartes modifié ({total})"
    print("[OK] Test 5 : Conservation des 52 cartes à chaque tour.")

    # 6. Détection de la fin de partie
    assert len(partie_test.j1.main) == 0 or len(partie_test.j2.main) == 0 or partie_test.tour == 3000
    print("[OK] Test 6 : Fin de partie correctement détectée.")


if __name__ == "__main__":
    lancer_tests()
