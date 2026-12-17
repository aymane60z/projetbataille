import random
import tkinter as tk
from tkinter import messagebox
from bataille import Carte, Paquet, Joueur, Partie


class InterfaceBataille:
    """Interface graphique sobre (Tkinter) pour le jeu de la Bataille."""

    SYMBOLES = {
        "cœur": ("♥", "#c62828"),
        "carreau": ("♦", "#c62828"),
        "trèfle": ("♣", "#212121"),
        "pique": ("♠", "#212121"),
    }

    BG = "#f4f4f6"          # Fond gris très clair
    TEXTE = "#222222"       # Texte noir doux
    TEXTE_SECONDAIRE = "#555555"

    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.fenetre.title("Jeu de la Bataille")
        self.fenetre.geometry("620x500")
        self.fenetre.configure(bg=self.BG)
        self.fenetre.resizable(False, False)

        self.partie = None
        self.table = []
        self.en_bataille = False
        self.max_tours = 3000

        self.construire_ecran_accueil()

    def nettoyer_fenetre(self):
        for widget in self.fenetre.winfo_children():
            widget.destroy()

    def construire_ecran_accueil(self):
        self.nettoyer_fenetre()

        cadre = tk.Frame(self.fenetre, bg=self.BG)
        cadre.pack(expand=True)

        tk.Label(
            cadre,
            text="Jeu de la Bataille",
            font=("Helvetica", 22, "bold"),
            bg=self.BG,
            fg=self.TEXTE,
        ).pack(pady=(0, 25))

        tk.Label(cadre, text="Prénom du Joueur 1 :", font=("Helvetica", 11), bg=self.BG, fg=self.TEXTE).pack()
        self.entree_j1 = tk.Entry(cadre, font=("Helvetica", 12), justify="center", width=22)
        self.entree_j1.insert(0, "Alice")
        self.entree_j1.pack(pady=(5, 15))

        tk.Label(cadre, text="Prénom du Joueur 2 :", font=("Helvetica", 11), bg=self.BG, fg=self.TEXTE).pack()
        self.entree_j2 = tk.Entry(cadre, font=("Helvetica", 12), justify="center", width=22)
        self.entree_j2.insert(0, "Bob")
        self.entree_j2.pack(pady=(5, 25))

        tk.Button(
            cadre,
            text="Lancer la partie",
            font=("Helvetica", 12, "bold"),
            bg="#e0e0e0",
            fg=self.TEXTE,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.demarrer_partie,
        ).pack()

    def demarrer_partie(self):
        nom1 = self.entree_j1.get().strip() or "Joueur 1"
        nom2 = self.entree_j2.get().strip() or "Joueur 2"

        self.partie = Partie(nom1, nom2)
        self.partie.preparer_jeu()
        self.table = []
        self.en_bataille = False

        self.construire_ecran_jeu()

    def construire_ecran_jeu(self):
        self.nettoyer_fenetre()

        self.label_tour = tk.Label(
            self.fenetre,
            text="Tour 0",
            font=("Helvetica", 16, "bold"),
            bg=self.BG,
            fg=self.TEXTE,
        )
        self.label_tour.pack(pady=(20, 10))

        # Zone centrale des cartes
        zone_tapis = tk.Frame(self.fenetre, bg=self.BG)
        zone_tapis.pack(pady=10)

        # Joueur 1
        cadre_j1 = tk.Frame(zone_tapis, bg=self.BG)
        cadre_j1.grid(row=0, column=0, padx=35)
        self.label_nom_j1 = tk.Label(cadre_j1, text=self.partie.j1.nom, font=("Helvetica", 13, "bold"), bg=self.BG, fg=self.TEXTE)
        self.label_nom_j1.pack()
        self.label_score_j1 = tk.Label(cadre_j1, text="26 cartes", font=("Helvetica", 11), bg=self.BG, fg=self.TEXTE_SECONDAIRE)
        self.label_score_j1.pack(pady=(0, 8))
        self.carte_j1_ui = self.creer_widget_carte(cadre_j1)
        self.carte_j1_ui.pack()

        tk.Label(zone_tapis, text="VS", font=("Helvetica", 15, "bold"), bg=self.BG, fg=self.TEXTE_SECONDAIRE).grid(row=0, column=1)

        # Joueur 2
        cadre_j2 = tk.Frame(zone_tapis, bg=self.BG)
        cadre_j2.grid(row=0, column=2, padx=35)
        self.label_nom_j2 = tk.Label(cadre_j2, text=self.partie.j2.nom, font=("Helvetica", 13, "bold"), bg=self.BG, fg=self.TEXTE)
        self.label_nom_j2.pack()
        self.label_score_j2 = tk.Label(cadre_j2, text="26 cartes", font=("Helvetica", 11), bg=self.BG, fg=self.TEXTE_SECONDAIRE)
        self.label_score_j2.pack(pady=(0, 8))
        self.carte_j2_ui = self.creer_widget_carte(cadre_j2)
        self.carte_j2_ui.pack()

        # Message d'état
        self.label_message = tk.Label(
            self.fenetre,
            text="Choisissez de jouer un tour ou de finir la partie automatiquement.",
            font=("Helvetica", 11),
            bg=self.BG,
            fg=self.TEXTE,
            wraplength=540,
        )
        self.label_message.pack(pady=15)

        # Boutons
        zone_boutons = tk.Frame(self.fenetre, bg=self.BG)
        zone_boutons.pack(pady=5)

        self.bouton_jouer = tk.Button(
            zone_boutons,
            text="Jouer un tour",
            font=("Helvetica", 11, "bold"),
            bg="#e0e0e0",
            fg=self.TEXTE,
            padx=14,
            pady=7,
            cursor="hand2",
            command=self.jouer_un_tour,
        )
        self.bouton_jouer.grid(row=0, column=0, padx=6)

        self.bouton_finir = tk.Button(
            zone_boutons,
            text="Finir la partie",
            font=("Helvetica", 11),
            bg="#e0e0e0",
            fg=self.TEXTE,
            padx=14,
            pady=7,
            cursor="hand2",
            command=self.finir_partie,
        )
        self.bouton_finir.grid(row=0, column=1, padx=6)

        tk.Button(
            zone_boutons,
            text="Nouvelle partie",
            font=("Helvetica", 11),
            bg="#ffffff",
            fg=self.TEXTE,
            padx=14,
            pady=7,
            cursor="hand2",
            command=self.construire_ecran_accueil,
        ).grid(row=0, column=2, padx=6)

    def creer_widget_carte(self, parent):
        carte = tk.Frame(parent, width=130, height=185, bg="white", relief="solid", bd=1)
        carte.pack_propagate(False)
        texte = tk.Label(carte, text="?", font=("Helvetica", 40), bg="white", fg="#b0b0b0")
        texte.pack(expand=True)
        carte.label = texte
        return carte

    def afficher_carte(self, widget_carte, carte: Carte):
        symbole, couleur_hex = self.SYMBOLES[carte.couleur]
        noms_courts = {1: "A", 11: "V", 12: "D", 13: "R"}
        val_txt = noms_courts.get(carte.valeur, str(carte.valeur))
        widget_carte.label.config(text=f"{val_txt}\n{symbole}", font=("Helvetica", 36, "bold"), fg=couleur_hex)

    def mettre_a_jour_scores(self):
        self.label_score_j1.config(text=f"{len(self.partie.j1.main)} cartes")
        self.label_score_j2.config(text=f"{len(self.partie.j2.main)} cartes")

    def jouer_un_tour(self, afficher=True):
        j1, j2 = self.partie.j1, self.partie.j2

        if not j1.a_des_cartes() or not j2.a_des_cartes():
            if afficher:
                self.terminer_partie()
            return False

        if not self.en_bataille:
            self.partie.tour += 1
            self.table = []
        else:
            if len(j1.main) < 2 or len(j2.main) < 2:
                if len(j1.main) < 2:
                    j1.main.clear()
                else:
                    j2.main.clear()
                if afficher:
                    self.mettre_a_jour_scores()
                    self.terminer_partie("Un joueur n'a plus assez de cartes pour la bataille.")
                return False
            self.table.append(j1.jouer_carte())
            self.table.append(j2.jouer_carte())

        c1 = j1.jouer_carte()
        c2 = j2.jouer_carte()
        self.table.extend([c1, c2])

        if afficher:
            self.label_tour.config(text=f"Tour {self.partie.tour}")
            self.afficher_carte(self.carte_j1_ui, c1)
            self.afficher_carte(self.carte_j2_ui, c2)

        if c1 > c2:
            random.shuffle(self.table)
            j1.recevoir_cartes(self.table)
            self.en_bataille = False
            if afficher:
                self.label_message.config(
                    text=f"{j1.nom} gagne le pli ({c1} bat {c2}) et remporte {len(self.table)} cartes."
                )
                self.bouton_jouer.config(text="Jouer un tour")
        elif c2 > c1:
            random.shuffle(self.table)
            j2.recevoir_cartes(self.table)
            self.en_bataille = False
            if afficher:
                self.label_message.config(
                    text=f"{j2.nom} gagne le pli ({c2} bat {c1}) et remporte {len(self.table)} cartes."
                )
                self.bouton_jouer.config(text="Jouer un tour")
        else:
            self.en_bataille = True
            if afficher:
                self.label_message.config(
                    text=f"Bataille ! {c1} égalise {c2}. Cliquez pour poser 1 carte cachée + 1 carte décisive."
                )
                self.bouton_jouer.config(text="Jouer la bataille")

        if afficher:
            self.mettre_a_jour_scores()
            if not self.en_bataille and (not j1.a_des_cartes() or not j2.a_des_cartes()):
                self.terminer_partie()

        return True

    def finir_partie(self):
        """Enchaîne automatiquement les tours jusqu'à la fin de la partie."""
        j1, j2 = self.partie.j1, self.partie.j2

        while j1.a_des_cartes() and j2.a_des_cartes() and self.partie.tour < self.max_tours:
            continuer = self.jouer_un_tour(afficher=False)
            if not continuer:
                break

        self.label_tour.config(text=f"Tour {self.partie.tour}")
        self.mettre_a_jour_scores()

        if self.partie.tour >= self.max_tours and j1.a_des_cartes() and j2.a_des_cartes():
            self.terminer_partie(f"Limite de {self.max_tours} tours atteinte (match nul).")
        else:
            self.terminer_partie()

    def terminer_partie(self, raison=""):
        self.bouton_jouer.config(state="disabled")
        self.bouton_finir.config(state="disabled")

        if raison and "match nul" in raison.lower():
            msg = raison
        else:
            gagnant = self.partie.j1.nom if self.partie.j1.a_des_cartes() else self.partie.j2.nom
            msg = f"{raison}\n\n" if raison else ""
            msg += f"Vainqueur : {gagnant} en {self.partie.tour} tours."

        self.label_message.config(text=msg.replace("\n\n", " "))
        messagebox.showinfo("Fin de la partie", msg)


if __name__ == "__main__":
    fenetre = tk.Tk()
    app = InterfaceBataille(fenetre)
    fenetre.mainloop()
