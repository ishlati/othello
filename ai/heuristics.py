# Matrice des valeurs strategiques des cases
POIDS_POSITIONS = [
    [100, -20,  10,   5,   5,  10, -20, 100],
    [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
    [ 10,  -2,  10,   1,   1,  10,  -2,  10],
    [  5,  -2,   1,   1,   1,   1,  -2,   5],
    [  5,  -2,   1,   1,   1,   1,  -2,   5],
    [ 10,  -2,  10,   1,   1,  10,  -2,  10],
    [-20, -50,  -2,  -2,  -2,  -2, -50, -20],
    [100, -20,  10,   5,   5,  10, -20, 100]
]


def evaluer_plateau(plateau, couleur_ia):
    adversaire = 'BLANC' if couleur_ia == 'NOIR' else 'NOIR'
    
    # Score des positions strategiques
    score_position = 0
    for i in range(8):
        for j in range(8):
            case = plateau.get_case(i, j)
            if case == couleur_ia:
                score_position += POIDS_POSITIONS[i][j]
            elif case == adversaire:
                score_position -= POIDS_POSITIONS[i][j]
    
    # Score de mobilite
    from game.rules import ReglesOthello
    coups_ia = len(ReglesOthello.trouver_coups_valides(plateau, couleur_ia))
    coups_adv = len(ReglesOthello.trouver_coups_valides(plateau, adversaire))
    score_mobilite = (coups_ia - coups_adv) * 10
    
    # Score de difference de pions
    comptes = plateau.compter_pions()
    score_pions = comptes[couleur_ia] - comptes[adversaire]
    
    # Combinaison ponderee
    score_total = (0.6 * score_position + 
                   0.25 * score_mobilite + 
                   0.15 * score_pions)
    
    return score_total