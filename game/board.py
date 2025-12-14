class Board:
    def __init__(self):
        self.taille = 8
        # On initialise un plateau vide
        self.grille = [[None for _ in range(8)] for _ in range(8)]
        self.initialiser()
    
    def initialiser(self):
        # Position de depart du jeu
        self.grille[3][3] = 'BLANC'
        self.grille[3][4] = 'NOIR'
        self.grille[4][3] = 'NOIR'
        self.grille[4][4] = 'BLANC'
    
    def get_case(self, ligne, col):
        if 0 <= ligne < 8 and 0 <= col < 8:
            return self.grille[ligne][col]
        return None
    
    def placer_pion(self, ligne, col, couleur):
        self.grille[ligne][col] = couleur
    
    def copier(self):
        # Creer une copie du plateau pour les simulations
        nouveau = Board()
        nouveau.grille = [ligne[:] for ligne in self.grille]
        return nouveau
    
    def compter_pions(self):
        noir = 0
        blanc = 0
        for ligne in self.grille:
            for case in ligne:
                if case == 'NOIR':
                    noir += 1
                elif case == 'BLANC':
                    blanc += 1
        return {'NOIR': noir, 'BLANC': blanc}
    
    def est_plein(self):
        for ligne in self.grille:
            if None in ligne:
                return False
        return True