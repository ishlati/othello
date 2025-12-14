class ReglesOthello:
    # Les 8 directions possibles
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    
    @staticmethod
    def trouver_coups_valides(plateau, couleur):
        coups = []
        for i in range(8):
            for j in range(8):
                if plateau.get_case(i, j) is None:
                    if ReglesOthello.est_coup_valide(plateau, i, j, couleur):
                        coups.append((i, j))
        return coups
    
    @staticmethod
    def est_coup_valide(plateau, ligne, col, couleur):
        adversaire = 'BLANC' if couleur == 'NOIR' else 'NOIR'
        
        # On verifie dans chaque direction
        for dx, dy in ReglesOthello.DIRECTIONS:
            if ReglesOthello.verifier_direction(plateau, ligne, col, dx, dy, couleur, adversaire):
                return True
        return False
    
    @staticmethod
    def verifier_direction(plateau, ligne, col, dx, dy, couleur, adversaire):
        x = ligne + dx
        y = col + dy
        trouve_adversaire = False
        
        while 0 <= x < 8 and 0 <= y < 8:
            case = plateau.get_case(x, y)
            
            if case == adversaire:
                trouve_adversaire = True
            elif case == couleur and trouve_adversaire:
                return True
            else:
                break
            
            x += dx
            y += dy
        
        return False
    
    @staticmethod
    def jouer_coup(plateau, ligne, col, couleur):
        plateau.placer_pion(ligne, col, couleur)
        adversaire = 'BLANC' if couleur == 'NOIR' else 'NOIR'
        
        # Retourner les pions dans toutes les directions
        for dx, dy in ReglesOthello.DIRECTIONS:
            ReglesOthello.retourner_direction(plateau, ligne, col, dx, dy, couleur, adversaire)
    
    @staticmethod
    def retourner_direction(plateau, ligne, col, dx, dy, couleur, adversaire):
        a_retourner = []
        x = ligne + dx
        y = col + dy
        
        while 0 <= x < 8 and 0 <= y < 8:
            case = plateau.get_case(x, y)
            
            if case == adversaire:
                a_retourner.append((x, y))
            elif case == couleur:
                # On retourne tous les pions trouves
                for rx, ry in a_retourner:
                    plateau.placer_pion(rx, ry, couleur)
                break
            else:
                break
            
            x += dx
            y += dy