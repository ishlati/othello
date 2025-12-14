from abc import ABC, abstractmethod

class Joueur(ABC):
    def __init__(self, couleur, nom):
        self.couleur = couleur
        self.nom = nom
    
    @abstractmethod
    def choisir_coup(self, plateau, coups_possibles):
        pass


class JoueurHumain(Joueur):
    def __init__(self, couleur, nom, interface):
        super().__init__(couleur, nom)
        self.interface = interface
    
    def choisir_coup(self, plateau, coups_possibles):
        while True:
            coup = self.interface.demander_coup()
            
            if coup and coup in coups_possibles:
                return coup
            
            self.interface.afficher_message("Coup invalide! Reessayez.")


class JoueurIA(Joueur):
    def __init__(self, couleur, nom, difficulte=2):
        super().__init__(couleur, nom)
        self.difficulte = difficulte
    
    def choisir_coup(self, plateau, coups_possibles):
        if not coups_possibles:
            return None
        
        from ai.minimax import IA
        intelligence = IA(self.couleur, self.difficulte)
        return intelligence.meilleur_coup(plateau, coups_possibles)