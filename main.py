from game.board import Board
from game.rules import ReglesOthello
from game.player import JoueurHumain, JoueurIA
from interface.terminal_view import InterfaceTerminal
from interface.gui_view import InterfaceGraphique


class Othello:
    def __init__(self, interface, joueur_noir, joueur_blanc):
        self.plateau = Board()
        self.regles = ReglesOthello()
        self.interface = interface
        self.joueurs = {
            'NOIR': joueur_noir,
            'BLANC': joueur_blanc
        }
        self.tour_actuel = 'NOIR'
    
    def jouer(self):
        self.interface.afficher_message("=== Bienvenue dans Othello ===")
        
        while True:
            joueur = self.joueurs[self.tour_actuel]
            coups = self.regles.trouver_coups_valides(self.plateau, self.tour_actuel)
            
            self.interface.afficher_plateau(self.plateau, coups)
            self.interface.afficher_score(self.plateau.compter_pions())
            
            if not coups:
                autre_couleur = 'BLANC' if self.tour_actuel == 'NOIR' else 'NOIR'
                coups_autre = self.regles.trouver_coups_valides(self.plateau, autre_couleur)
                
                if not coups_autre:
                    self.terminer_partie()
                    break
                
                self.interface.afficher_message(f"{joueur.nom} passe son tour")
                import time
                time.sleep(2)
                self.tour_actuel = autre_couleur
                continue
            
            self.interface.afficher_message(f"Tour de {joueur.nom} ({self.tour_actuel})")
            coup = joueur.choisir_coup(self.plateau, coups)
            
            if coup:
                self.regles.jouer_coup(self.plateau, coup[0], coup[1], self.tour_actuel)
                self.tour_actuel = 'BLANC' if self.tour_actuel == 'NOIR' else 'NOIR'
    
    def terminer_partie(self):
        self.interface.afficher_plateau(self.plateau)
        comptes = self.plateau.compter_pions()
        self.interface.afficher_score(comptes)
        
        if comptes['NOIR'] > comptes['BLANC']:
            gagnant = self.joueurs['NOIR'].nom
        elif comptes['BLANC'] > comptes['NOIR']:
            gagnant = self.joueurs['BLANC'].nom
        else:
            gagnant = "Egalite"
        
        self.interface.afficher_message(f"Partie terminee! Gagnant: {gagnant}")
        
        import time
        time.sleep(5)


def main():
    print("\n" + "="*50)
    print("           OTHELLO - Projet IA")
    print("="*50)
    
    # Choix de l'interface
    print("\nType d'interface:")
    print("1 - Terminal (texte)")
    print("2 - Graphique (fenetre)")
    choix_interface = input("Votre choix (1 ou 2): ").strip()
    
    if choix_interface == '2':
        interface = InterfaceGraphique()
    else:
        interface = InterfaceTerminal()
    
    print("\nMode de jeu:")
    print("1 - Humain vs Humain")
    print("2 - Humain vs IA")
    
    choix = input("\nVotre choix (1 ou 2): ").strip()
    
    if choix == '1':
        j1 = JoueurHumain('NOIR', 'Joueur 1', interface)
        j2 = JoueurHumain('BLANC', 'Joueur 2', interface)
    
    elif choix == '2':
        print("\nQui commence?")
        print("1 - Vous (Noir)")
        print("2 - IA (Noir)")
        debut = input("Votre choix: ").strip()
        
        print("\nDifficulte:")
        print("1 - Facile")
        print("2 - Moyen")
        print("3 - Difficile")
        diff = input("Votre choix: ").strip()
        
        niveau = int(diff) if diff in ['1', '2', '3'] else 2
        
        if debut == '1':
            j1 = JoueurHumain('NOIR', 'Vous', interface)
            j2 = JoueurIA('BLANC', 'IA', niveau)
        else:
            j1 = JoueurIA('NOIR', 'IA', niveau)
            j2 = JoueurHumain('BLANC', 'Vous', interface)
    
    else:
        print("Choix invalide!")
        return
    
    jeu = Othello(interface, j1, j2)
    jeu.jouer()
    
    if isinstance(interface, InterfaceGraphique):
        interface.fermer()


if __name__ == "__main__":
    main()