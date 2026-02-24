# 🐍 Snort — Documentation Technique

## 🧠 Algorithmes Utilisés

### A — Rôle des fonctions principales

- **`newBoard()`** : crée une grille vide *n × n* remplie de cases neutres (`0`).
- **`displayBoard()`** : affiche le plateau avec légende et coordonnées.
- **`in_bounds()`** : vérifie que des coordonnées sont valides dans la grille.
- **`selectSquare()`** : demande au joueur de choisir une case valide.
- **`possibleSquare()`** : vérifie si un joueur peut poser un pion sur une case donnée.
- **`updateBoard()`** : place un pion et bloque les cases voisines pour l’adversaire.
- **`snake_case()`** : vérifie s’il reste des cases neutres (`0`) sur le plateau.
- **`again()`** : indique si le joueur peut encore jouer.
- **`snort()`** : boucle principale du jeu (tours, coups, victoire).
- **`main()`** : lance le jeu et demande la taille du plateau.

---

## 🎮 Déroulement d’une Partie

### 1. 🧱 Création du plateau

Le plateau est une matrice 2D contenant :

| Valeur | Signification |
|--------|----------------|
| `0` | Case neutre |
| `1` | Pion du joueur 1 (J1) — `x` |
| `2` | Pion du joueur 2 (J2) — `o` |
| `-1` | Case interdite à J2 |
| `-2` | Case interdite à J1 |

À l’affichage, seules les valeurs `1` et `2` apparaissent (`x` et `o`).  
Toutes les autres sont affichées `.` pour plus de lisibilité.

La taille du plateau est choisie par le joueur au lancement.

---

### 2. 📏 Vérification des coordonnées

`in_bounds()` garantit que les coordonnées `(i, j)` restent dans la grille, évitant les erreurs lors du blocage ou de la sélection des cases.

---

### 3. 🎯 Sélection d’une case

`selectSquare()` demande au joueur une position (ligne + colonne).  
`possibleSquare()` valide la case :

- J1 ne peut pas jouer sur : `2`, `-2`, `1`
- J2 ne peut pas jouer sur : `1`, `-1`, `2`

Seules les cases `0` sont autorisées.

---

### 4. 🧩 Poser un pion et bloquer les voisines

`updateBoard()` :

- place le pion (`1` pour J1, `2` pour J2)
- bloque les 4 cases voisines neutres :

| Joueur | Blocage appliqué |
|--------|------------------|
| J1 | `-1` (interdit à J2) |
| J2 | `-2` (interdit à J1) |

Ainsi, un joueur ne peut jamais poser un pion adjacent à celui de l’adversaire.

---

### 5. 🔍 Détection des cases neutres restantes

`snake_case()` vérifie s’il reste au moins une case `0`.  
S’il n’y en a plus → la partie se termine.

---

### 6. 🔄 Tour de jeu complet

`snort()` gère :

- l’initialisation du plateau  
- l’alternance J1 / J2  
- la vérification de la possibilité de jouer (`again()`)  
- la vérification des cases neutres (`snake_case()`)  
- la sélection d’une case (`selectSquare()`)  
- la pose du pion + blocage (`updateBoard()`)  
- l’affichage du plateau après chaque coup  

---

### 7. 🏆 Condition de victoire

Un joueur **perd** s’il ne peut plus jouer au début de son tour.  
Si le plateau ne contient plus de cases neutres (`0`), le **dernier joueur à avoir joué** est déclaré vainqueur.

---

## 🧾 Conclusion

Le programme permet de :

- créer et afficher la grille  
- sélectionner une case valide  
- appliquer les règles de pose et de blocage  
- gérer l’alternance des joueurs  
- détecter la fin de partie et déterminer le vainqueur  

Il constitue une implémentation complète et fidèle du jeu **Snort**.
