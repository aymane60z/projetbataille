# Jeu de la Bataille en Python (POO)

Mini-projet réalisé en Python permettant de jouer au jeu de cartes de la **Bataille** (jeu de 52 cartes) en console, développé selon les principes de la **Programmation Orientée Objet (POO)**.

---

## Fonctionnalités

- Génération automatique d'un jeu complet de **52 cartes** (4 couleurs × 13 valeurs).
- Gestion réaliste de la hiérarchie des cartes (**As > Roi > Dame > Valet > 10 ... > 2**).
- Mélange aléatoire et distribution équitable (26 cartes par joueur).
- **Deux modes de jeu en console** :
  - **Mode Duel à 2 joueurs** : saisie des prénoms et tour par tour interactif (`Entrée` pour poser sa carte).
  - **Mode Simulation rapide** : déroulement automatique de la partie jusqu'au vainqueur.
- Gestion complète des égalités (**Batailles** simples ou en cascade).
- Suite de tests unitaires automatisés pour valider le bon fonctionnement du programme.

---

## Architecture du projet (Conception POO)

Le projet s'articule autour de **4 classes** principales qui interagissent entre elles :

| Classe | Rôle | Attributs principaux | Méthodes clés |
| :--- | :--- | :--- | :--- |
| **`Carte`** | Représente une carte unique | `valeur` (1 à 13), `couleur` | `__str__()`, `force()`, `__gt__()`, `__eq__()` |
| **`Paquet`** | Génère et prépare le jeu de 52 cartes | `cartes` (liste de `Carte`) | `melanger()`, `distribuer()` |
| **`Joueur`** | Gère un participant et sa pile de cartes | `nom`, `main` (liste de `Carte`) | `recevoir_cartes()`, `jouer_carte()`, `a_des_cartes()` |
| **`Partie`** | Arbitre et orchestre le déroulement du jeu | `j1`, `j2`, `paquet`, `tour` | `preparer_jeu()`, `jouer_tour()`, `lancer()` |

### Schéma d'interaction
1. **`Partie`** instancie un **`Paquet`** (qui génère 52 objets **`Carte`**) ainsi que deux **`Joueur`**.
2. **`Partie`** mélange le **`Paquet`** et distribue 26 **`Carte`** dans la `main` de chaque **`Joueur`**.
3. À chaque tour, **`Partie`** demande à chaque **`Joueur`** de poser sa carte du dessus, compare leur force, gère les éventuelles batailles, et attribue le pli au gagnant.

---
## Captures d'écran et tests

1. screentest1.png
Là, j'ai lancé mon fichier test_bataille.py dans le terminal. Les 6 tests passent tous ([OK]), donc tout marche comme prévu (les 52 cartes, la distribution 26/26, les comparaisons, les batailles, le total des cartes et la fin de partie).

2. batailleChoisireautreque1&2.png
J'ai testé ce qui se passe si on tape n'importe quoi (ici *) au lieu de 1 ou 2 pour choisir le mode, et pareil pour les prénoms. Le jeu ne bug pas : il lance quand même la partie en mode 2 joueurs par défaut.

3. carteprob.png
J'ai essayé de mettre des chiffres (1) comme prénoms et de choisir le mode 2 (simulation rapide). Ça passe sans erreur et le jeu se lance bien.

4. carte1.png
C'est un bug que j'ai trouvé en testant : avant correction, la Dame de trèfle battait l'As de trèfle parce que l'As avait la valeur 1. Je l'ai corrigé depuis en ajoutant une fonction force() pour que l'As soit plus fort que le Roi et la Dame.

5. cartevictoiresansmess.png
Un test sur une très longue partie (tour 886 !). On voit qu'Alice a 50 cartes et Bob 2, donc le total fait toujours 52 : il n'y a aucune carte perdue ou en double même après plein de tours.


## Structure des fichiers

```text
├── bataille.py        # Code principal du jeu (classes + boucle de jeu)
├── test_bataille.py   # Script de tests et validation
└── README.md          # Documentation du projet

