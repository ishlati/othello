from ai.heuristics import evaluer_plateau
from game.rules import ReglesOthello


class IA:
    def __init__(self, couleur, profondeur=2):
        self.couleur = couleur
        self.adversaire = 'BLANC' if couleur == 'NOIR' else 'NOIR'
        self.profondeur = profondeur
    
    def meilleur_coup(self, plateau, coups_possibles):
        if not coups_possibles:
            return None
        
        print(f"\nL'IA reflechit (profondeur {self.profondeur})...")
        
        meilleur = None
        meilleur_score = float('-inf')
        
        for coup in coups_possibles:
            test = plateau.copier()
            ReglesOthello.jouer_coup(test, coup[0], coup[1], self.couleur)
            
            score = self.minimax(test, self.profondeur - 1, False, float('-inf'), float('inf'))
            
            notation = self.convertir_notation(coup)
            print(f"  Coup {notation}: {score:.1f}")
            
            if score > meilleur_score:
                meilleur_score = score
                meilleur = coup
        
        print(f"L'IA joue en {self.convertir_notation(meilleur)}\n")
        return meilleur
    
    def minimax(self, plateau, profondeur, maximisant, alpha, beta):
        if profondeur == 0:
            return evaluer_plateau(plateau, self.couleur)
        
        if maximisant:
            return self.maximiser(plateau, profondeur, alpha, beta)
        else:
            return self.minimiser(plateau, profondeur, alpha, beta)
    
    def maximiser(self, plateau, profondeur, alpha, beta):
        coups = ReglesOthello.trouver_coups_valides(plateau, self.couleur)
        
        if not coups:
            return evaluer_plateau(plateau, self.couleur)
        
        max_eval = float('-inf')
        
        for coup in coups:
            test = plateau.copier()
            ReglesOthello.jouer_coup(test, coup[0], coup[1], self.couleur)
            
            eval = self.minimax(test, profondeur - 1, False, alpha, beta)
            max_eval = max(max_eval, eval)
            
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        
        return max_eval
    
    def minimiser(self, plateau, profondeur, alpha, beta):
        coups = ReglesOthello.trouver_coups_valides(plateau, self.adversaire)
        
        if not coups:
            return evaluer_plateau(plateau, self.couleur)
        
        min_eval = float('inf')
        
        for coup in coups:
            test = plateau.copier()
            ReglesOthello.jouer_coup(test, coup[0], coup[1], self.adversaire)
            
            eval = self.minimax(test, profondeur - 1, True, alpha, beta)
            min_eval = min(min_eval, eval)
            
            beta = min(beta, eval)
            if beta <= alpha:
                break
        
        return min_eval
    
    def convertir_notation(self, coup):
        if not coup:
            return "None"
        ligne, col = coup
        return f"{chr(ord('a') + col)}{ligne + 1}"