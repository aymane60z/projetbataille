import random


class Carte:
    
    """Représente une carte unique avec une valeur (1 à 13) et une couleur."""

    def __init__(self, valeur, couleur):
        self.valeur = valeur
        self.couleur = couleur

    def __str__(self):
        noms = {1: "As", 11: "Valet", 12: "Dame", 13: "Roi"}
        nom_valeur = noms.get(self.valeur, str(self.valeur))
        return f"{nom_valeur} de {self.couleur}"

    def force(self):
        # L'As (valeur 1) a une force de 14 pour battre le Roi (13) et la Dame (12)
        if self.valeur == 1:
            return 14
        return self.valeur

    def __gt__(self, autre_carte):
        return self.force() > autre_carte.force()

    def __eq__(self, autre_carte):
        return self.valeur == autre_carte.valeur


class Paquet:
    """Gère le paquet complet de 52 cartes."""

    def __init__(self):
        self.cartes = []
        couleurs = ["cœur", "carreau", "trèfle", "pique"]
        for couleur in couleurs:
            for valeur in range(1, 14):
                self.cartes.append(Carte(valeur, couleur))

    def melanger(self):
        random.shuffle(self.cartes)

    def distribuer(self):
        return self.cartes[:26], self.cartes[26:]


class Joueur:
    """Représente un joueur et sa pile de cartes."""

    def __init__(self, nom):
        self.nom = nom
        self.main = []

    def recevoir_cartes(self, nouvelles_cartes):
        self.main.extend(nouvelles_cartes)

    def jouer_carte(self):
        if len(self.main) > 0:
            return self.main.pop(0)
        return None

    def a_des_cartes(self):
        return len(self.main) > 0


class Partie:
    """Gère le déroulement complet d'une partie de bataille."""

    def __init__(self, nom_j1, nom_j2):
        self.j1 = Joueur(nom_j1)
        self.j2 = Joueur(nom_j2)
        self.paquet = Paquet()
        self.tour = 0

    def preparer_jeu(self):
        self.paquet.melanger()
        tas1, tas2 = self.paquet.distribuer()
        self.j1.recevoir_cartes(tas1)
        self.j2.recevoir_cartes(tas2)

    def jouer_tour(self, afficher=True, mode_deux_joueurs=False):
        """Joue un tour (et gère les batailles en cascade). Retourne False si fin de partie."""
        self.tour += 1
        table = []

        while True:
            if not self.j1.a_des_cartes() or not self.j2.a_des_cartes():
                return False

            if afficher:
                print(f"\n================ TOUR {self.tour} ================")

            # Tour du Joueur 1
            if mode_deux_joueurs:
                input(f"[{self.j1.nom}] Appuie sur Entrée pour poser ta carte...")
            c1 = self.j1.jouer_carte()
            if afficher:
                print(f"  {self.j1.nom} pose : {c1}")

            # Tour du Joueur 2
            if mode_deux_joueurs:
                input(f"[{self.j2.nom}] Appuie sur Entrée pour poser ta carte...")
            c2 = self.j2.jouer_carte()
            if afficher:
                print(f"  {self.j2.nom} pose : {c2}")

            table.extend([c1, c2])

            if c1 > c2:
                random.shuffle(table)
                self.j1.recevoir_cartes(table)
                if afficher:
                    print(f"\n-> {self.j1.nom} remporte {len(table)} cartes !")
                    print(f"Score : {self.j1.nom} ({len(self.j1.main)} cartes) | {self.j2.nom} ({len(self.j2.main)} cartes)")
                return True

            elif c2 > c1:
                random.shuffle(table)
                self.j2.recevoir_cartes(table)
                if afficher:
                    print(f"\n-> {self.j2.nom} remporte {len(table)} cartes !")
                    print(f"Score : {self.j1.nom} ({len(self.j1.main)} cartes) | {self.j2.nom} ({len(self.j2.main)} cartes)")
                return True

            else:
                if afficher:
                    print("\n*** BATAILLE ! Égalité ! ***")
                if len(self.j1.main) < 2 or len(self.j2.main) < 2:
                    if afficher:
                        print("Un joueur n'a plus assez de cartes pour la bataille.")
                    if len(self.j1.main) < 2:
                        self.j1.main.clear()
                    else:
                        self.j2.main.clear()
                    return False

                if mode_deux_joueurs:
                    input("Appuyez sur Entrée pour poser chacun une carte face cachée...")
                table.append(self.j1.jouer_carte())
                table.append(self.j2.jouer_carte())
                if afficher:
                    print("Chaque joueur a posé une carte face cachée. Place au duel décisif !")

    def lancer(self, mode_rapide=False, mode_deux_joueurs=False):
        self.preparer_jeu()
        print(f"\nDébut de la partie : {self.j1.nom} VS {self.j2.nom} (26 cartes chacun)")

        while self.j1.a_des_cartes() and self.j2.a_des_cartes() and self.tour < 3000:
            self.jouer_tour(afficher=not mode_rapide, mode_deux_joueurs=mode_deux_joueurs)

        print("\n================ FIN DE LA PARTIE ================")
        if self.tour >= 3000:
            print("Match nul (limite de 3000 tours atteinte).")
        elif self.j1.a_des_cartes():
            print(f"Vainqueur : {self.j1.nom} en {self.tour} tours !")
        else:
            print(f"Vainqueur : {self.j2.nom} en {self.tour} tours !")


# --- LANCEMENT DU PROGRAMME ---
if __name__ == "__main__":
    print("=== JEU DE LA BATAILLE ===")
    nom1 = input("Prénom du Joueur 1 : ").strip() or "Joueur 1"
    nom2 = input("Prénom du Joueur 2 : ").strip() or "Joueur 2"

    print("\nChoisissez un mode de jeu :")
    print("1 : Duel à deux (chacun appuie sur Entrée pour poser sa carte)")
    print("2 : Simulation rapide (résultat immédiat)")
    choix = input("Votre choix (1 ou 2) : ").strip()

    partie = Partie(nom1, nom2)
    if choix == "2":
        partie.lancer(mode_rapide=True, mode_deux_joueurs=False)
    else:
        partie.lancer(mode_rapide=False, mode_deux_joueurs=True)
