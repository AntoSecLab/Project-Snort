# Création du plateau
def newBoard(n):
    board = []
    i = 0
    while i < n:
        ligne = []
        j = 0
        while j < n:
            ligne.append(0)
            
            j = j + 1
        board.append(ligne)
        i = i + 1
    return board


# Affichage de la grille dans la console
def displayBoard(board, n):
    print("Légende : . =vide | x =Joueur-1 | o =Joueur-2")
    i = 0
    while i < n:
        print(str(i + 1).rjust(2) + "|", end=" ")
        j = 0
        while j < n:
            cell = board[i][j]
            if cell == 0:
                ch = "."
            elif cell == 1:
                ch = "x"
            elif cell == 2:
                ch = "o"
            else:
                ch = "."
            print(ch.rjust(2), end=" ")
            j = j + 1
        print()
        i = i + 1
    print("    " + "---" * n)
    print("   ", end=" ")
    j = 1
    while j <= n:
        print(str(j).rjust(2), end=" ")
        j = j + 1
    print()


# Vérifie que (i, j) est une case existante dans la grille
def in_bounds(n, i, j):
    return (i >= 0) and (i < n) and (j >= 0) and (j < n)


# Vérifie si le joueur p peut jouer sur la case (i, j)
def possibleSquare(board, n, i, j, p):
    if not in_bounds(n, i, j):
        print(f"Case hors plateau (entrez des numéros entre 1 et {n}).")
        return False

    if p:  
        if board[i][j] == 2 or board[i][j] == -2:
            print("Case illicite : déjà prise par l'adversaire ou interdite pour vous.")
            return False
        if board[i][j] == 1:
            print("Case déjà prise par vous.")
            return False
        return True
    else:  
        if board[i][j] == 1 or board[i][j] == -1:
            print("Case interdite : déjà prise par l'adversaire ou interdite pour vous.")
            return False
        if board[i][j] == 2:
            print("Case déjà prise par vous.")
            return False
        return True


# Demande au joueur de choisir une case correcte
def selectSquare(board, n, p):
    while True:
        try:
            saisie = input("Sélectionnez une case (ligne colonne) : ").strip()
            morceaux = saisie.split()
            if len(morceaux) != 2:
                print("Entrez deux entiers : ligne puis colonne (ex : 2 3).")
                continue
            i = int(morceaux[0]) - 1
            j = int(morceaux[1]) - 1
            if possibleSquare(board, n, i, j, p):
                return i, j
        except ValueError:
            print("Entrée invalide. Exemple : 2 3")


# Pose le pion du joueur p sur la case (i, j) et bloque les voisines
def updateBoard(board, n, i, j, p):
    if p:
        board[i][j] = 1
    else:
        board[i][j] = 2

    voisins = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
    for ii, jj in voisins:
        if in_bounds(n, ii, jj) and board[ii][jj] == 0:
            if p:
                board[ii][jj] = -1   
            else:
                board[ii][jj] = -2  


# Vérifie s'il reste au moins une case 0 dans la grille
def snake_case(board):
    i = 0
    while i < len(board):
        if 0 in board[i]:
            return True
        i = i + 1
    return False


# Vérifie si le joueur p a au moins un coup possible
def again(board, n, p):
    i = 0
    while i < n:
        j = 0
        while j < n:
            if p:  
                if board[i][j] != 2 and board[i][j] != -2 and board[i][j] != 1:
                    return True
            else:  
                if board[i][j] != 1 and board[i][j] != -1 and board[i][j] != 2:
                    return True
            j = j + 1
        i = i + 1
    return False


# Fonction qui lance et gère une partie de Snort
def snort(n):
    board = newBoard(n)
    displayBoard(board, n)

    tour_j1 = False 

    while True:
        tour_j1 = not tour_j1
        print("Joueur 1 :" if tour_j1 else "Joueur 2 :")

        # Plus de coup légal pour ce joueur -> il perd
        if not again(board, n, tour_j1):
            if tour_j1:
                print("Joueur 2 a gagné !")
            else:
                print("Joueur 1 a gagné !")
            break

        # Plateau plein (plus de 0) -> le dernier à avoir joué gagne
        if not snake_case(board):
            print("Plus de cases neutres.")
            if tour_j1:
                print("Joueur 2 a gagné !")
            else:
                print("Joueur 1 a gagné !")
            break

        # Le joueur choisit une case autorisée et on pose le pion
        i, j = selectSquare(board, n, tour_j1) 
        updateBoard(board, n, i, j, tour_j1)   
        displayBoard(board, n)

# Fonction principale qui lance le jeu
def main():
    while True:
        try:
            n = int(input("Taille du plateau (n × n) : "))
            if n > 0:
                break
        except ValueError:
            print("Veuillez entrer un entier valide.")
    snort(n)

if __name__ == "__main__":
    main()
