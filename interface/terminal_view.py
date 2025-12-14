class InterfaceTerminal:
    SYMBOLES = {
        'NOIR': '⚫',
        'BLANC': '⚪',
        None: ' ·'
    }
    
    def afficher_plateau(self, plateau, coups_possibles=None):
        print("\n    a   b   c   d   e   f   g   h")
        print("  +---+---+---+---+---+---+---+---+")
        
        for i in range(8):
            print(f"{i+1} |", end="")
            
            for j in range(8):
                if coups_possibles and (i, j) in coups_possibles:
                    print(" ✓ |", end="")
                else:
                    case = plateau.get_case(i, j)
                    symbole = self.SYMBOLES[case]
                    print(f"{symbole} |", end="")
            
            print(f" {i+1}")
            if i < 7:
                print("  +---+---+---+---+---+---+---+---+")
        
        print("  +---+---+---+---+---+---+---+---+")
        print("    a   b   c   d   e   f   g   h\n")
    
    def afficher_score(self, comptes):
        print(f"\nScore - ⚫ Noir: {comptes['NOIR']}  ⚪ Blanc: {comptes['BLANC']}\n")
    
    def demander_coup(self):
        entree = input("Votre coup (ex: d3): ").strip().lower()
        
        if len(entree) == 2 and 'a' <= entree[0] <= 'h' and '1' <= entree[1] <= '8':
            col = ord(entree[0]) - ord('a')
            ligne = int(entree[1]) - 1
            return (ligne, col)
        
        return None
    
    def afficher_message(self, msg):
        print(f"\n{msg}\n")