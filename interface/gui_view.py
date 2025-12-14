import pygame
import sys
import math
import random

class InterfaceGraphique:
    def __init__(self):
        pygame.init()
        
        self.largeur_base = 800
        self.hauteur_base = 900
        
        self.ecran = pygame.display.set_mode((self.largeur_base, self.hauteur_base), 
                                             pygame.RESIZABLE)
        pygame.display.set_caption("🎮 Othello - Projet IA (F11 = Plein écran)")
        
        self.plein_ecran = False
        self.calculer_dimensions()
        
        # Palette de couleurs
        self.VERT_TRES_FONCE = (0, 80, 0)
        self.VERT_FONCE = (0, 100, 0)
        self.VERT_MOYEN = (34, 139, 34)
        self.VERT_CLAIR = (50, 155, 50)
        self.NOIR = (15, 15, 15)
        self.BLANC = (255, 255, 255)
        self.GRIS_FONCE = (35, 35, 40)
        self.JAUNE = (255, 223, 0)
        self.JAUNE_CLAIR = (255, 255, 100)
        self.OR = (255, 215, 0)
        
        self.coup_selectionne = None
        self.case_survol = None
        
        self.dernier_plateau = None
        self.derniers_coups = None
        self.derniers_comptes = None
        self.dernier_message = ""
        
        # Animations
        self.particules = []
        
        # Horloge pour les animations
        self.horloge = pygame.time.Clock()
    
    def calculer_dimensions(self):
        largeur, hauteur = self.ecran.get_size()
        
        taille_dispo_largeur = largeur - 140
        taille_dispo_hauteur = hauteur - 220
        
        self.taille_case = min(taille_dispo_largeur // 8, taille_dispo_hauteur // 8)
        self.marge = (largeur - 8 * self.taille_case) // 2
        self.marge_haut = 80
        
        taille_police = max(20, self.taille_case // 3)
        self.police_titre = pygame.font.Font(None, taille_police + 20)
        self.police = pygame.font.Font(None, taille_police + 10)
        self.petite_police = pygame.font.Font(None, taille_police)
    
    def basculer_plein_ecran(self):
        self.plein_ecran = not self.plein_ecran
        
        if self.plein_ecran:
            self.ecran = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            self.ecran = pygame.display.set_mode((self.largeur_base, self.hauteur_base), 
                                                 pygame.RESIZABLE)
        
        self.calculer_dimensions()
        if self.dernier_plateau:
            self.redessiner_tout()
    
    def dessiner_fond_simple(self):
        """Fond simple et propre"""
        self.ecran.fill(self.GRIS_FONCE)
    
    def creer_particule(self, x, y, couleur):
        """Cree une particule d'effet"""
        for _ in range(8):
            angle = random.uniform(0, 2 * math.pi)
            vitesse = random.uniform(2, 6)
            self.particules.append({
                'x': x,
                'y': y,
                'vx': math.cos(angle) * vitesse,
                'vy': math.sin(angle) * vitesse,
                'couleur': couleur,
                'vie': 30,
                'taille': random.randint(3, 6)
            })
    
    def mettre_a_jour_particules(self):
        """Met a jour et dessine les particules"""
        nouvelles_particules = []
        
        for p in self.particules:
            p['x'] += p['vx']
            p['y'] += p['vy']
            p['vy'] += 0.3
            p['vie'] -= 1
            
            if p['vie'] > 0:
                alpha = int(255 * (p['vie'] / 30))
                surf = pygame.Surface((p['taille'] * 2, p['taille'] * 2), pygame.SRCALPHA)
                couleur_avec_alpha = (*p['couleur'], alpha)
                pygame.draw.circle(surf, couleur_avec_alpha, (p['taille'], p['taille']), p['taille'])
                self.ecran.blit(surf, (int(p['x'] - p['taille']), int(p['y'] - p['taille'])))
                nouvelles_particules.append(p)
        
        self.particules = nouvelles_particules
    
    def dessiner_plateau_texture(self):
        """Dessine un plateau avec texture bois realiste"""
        bordure_ext = pygame.Rect(self.marge - 15, self.marge_haut - 15, 
                                  8 * self.taille_case + 30, 8 * self.taille_case + 30)
        
        ombre = pygame.Rect(bordure_ext.x + 5, bordure_ext.y + 5, 
                           bordure_ext.width, bordure_ext.height)
        pygame.draw.rect(self.ecran, (0, 0, 0), ombre, border_radius=15)
        
        pygame.draw.rect(self.ecran, (60, 40, 20), bordure_ext, border_radius=15)
        pygame.draw.rect(self.ecran, (80, 50, 25), bordure_ext, 8, border_radius=15)
        pygame.draw.rect(self.ecran, (120, 80, 40), bordure_ext, 4, border_radius=15)
        pygame.draw.rect(self.ecran, (160, 110, 60), bordure_ext, 2, border_radius=15)
        
        for i in range(8):
            for j in range(8):
                x = self.marge + j * self.taille_case
                y = self.marge_haut + i * self.taille_case
                
                if (i + j) % 2 == 0:
                    couleur = self.VERT_MOYEN
                else:
                    couleur = self.VERT_CLAIR
                
                rect = pygame.Rect(x, y, self.taille_case, self.taille_case)
                pygame.draw.rect(self.ecran, couleur, rect)
                
                pygame.draw.line(self.ecran, self.VERT_FONCE, (x, y), (x + self.taille_case, y), 1)
                pygame.draw.line(self.ecran, self.VERT_FONCE, (x, y), (x, y + self.taille_case), 1)
        
        for i in range(9):
            y_pos = self.marge_haut + i * self.taille_case
            x_pos = self.marge + i * self.taille_case
            
            pygame.draw.line(self.ecran, self.VERT_TRES_FONCE,
                           (self.marge, y_pos),
                           (self.marge + 8 * self.taille_case, y_pos), 3)
            
            pygame.draw.line(self.ecran, self.VERT_CLAIR,
                           (self.marge, y_pos + 1),
                           (self.marge + 8 * self.taille_case, y_pos + 1), 1)
            
            pygame.draw.line(self.ecran, self.VERT_TRES_FONCE,
                           (x_pos, self.marge_haut),
                           (x_pos, self.marge_haut + 8 * self.taille_case), 3)
            
            pygame.draw.line(self.ecran, self.VERT_CLAIR,
                           (x_pos + 1, self.marge_haut),
                           (x_pos + 1, self.marge_haut + 8 * self.taille_case), 1)
    
    def dessiner_coordonnees_simples(self):
        """Coordonnees simples et nettes"""
        for i in range(8):
            lettre = self.petite_police.render(chr(ord('A') + i), True, self.BLANC)
            pos_x = self.marge + i * self.taille_case + self.taille_case // 2
            pos_y = self.marge_haut - 35
            
            rect_lettre = lettre.get_rect(center=(pos_x, pos_y))
            
            pygame.draw.circle(self.ecran, (50, 50, 50), (pos_x, pos_y), 20)
            self.ecran.blit(lettre, rect_lettre)
            
            chiffre = self.petite_police.render(str(i + 1), True, self.BLANC)
            pos_x = self.marge - 35
            pos_y = self.marge_haut + i * self.taille_case + self.taille_case // 2
            
            rect_chiffre = chiffre.get_rect(center=(pos_x, pos_y))
            
            pygame.draw.circle(self.ecran, (50, 50, 50), (pos_x, pos_y), 20)
            self.ecran.blit(chiffre, rect_chiffre)
    
    def dessiner_pion_elegant(self, x, y, couleur, scale=1.0):
        """Dessine un pion elegant avec ombre"""
        rayon = int(self.taille_case * 0.35 * scale)
        
        ombre_offset = int(4 * scale)
        pygame.draw.circle(self.ecran, (0, 0, 0), 
                          (x + ombre_offset, y + ombre_offset), rayon)
        
        if couleur == 'NOIR':
            for i in range(rayon, 0, -1):
                ratio = i / rayon
                gris = int(15 + 30 * (1 - ratio))
                pygame.draw.circle(self.ecran, (gris, gris, gris), (x, y), i)
            
            pygame.draw.circle(self.ecran, self.NOIR, (x, y), rayon)
            
            reflet_pos = (x - int(rayon * 0.4), y - int(rayon * 0.4))
            pygame.draw.circle(self.ecran, (80, 80, 80), reflet_pos, int(rayon * 0.3))
            
            pygame.draw.circle(self.ecran, (60, 60, 60), (x, y), rayon, 2)
        
        elif couleur == 'BLANC':
            for i in range(rayon, 0, -1):
                ratio = i / rayon
                gris = int(255 - 30 * (1 - ratio))
                pygame.draw.circle(self.ecran, (gris, gris, gris), (x, y), i)
            
            pygame.draw.circle(self.ecran, self.BLANC, (x, y), rayon)
            
            reflet_pos = (x - int(rayon * 0.4), y - int(rayon * 0.4))
            pygame.draw.circle(self.ecran, (255, 255, 255), reflet_pos, int(rayon * 0.3))
            
            pygame.draw.circle(self.ecran, (200, 200, 200), (x, y), rayon, 3)
    
    def dessiner_coups_possibles_animes(self, coups_possibles):
        """Coups possibles avec animation fluide"""
        if not coups_possibles:
            return
        
        temps = pygame.time.get_ticks()
        
        for coup in coups_possibles:
            i, j = coup
            centre_x = self.marge + j * self.taille_case + self.taille_case // 2
            centre_y = self.marge_haut + i * self.taille_case + self.taille_case // 2
            
            rayon_base = int(self.taille_case * 0.15)
            pulse = math.sin(temps / 300 + i + j) * 0.3 + 1
            rayon = int(rayon_base * pulse)
            
            if self.case_survol == coup:
                for r in range(int(rayon * 2), rayon, -2):
                    alpha = int(50 * (r - rayon) / rayon)
                    surf = pygame.Surface((r * 4, r * 4), pygame.SRCALPHA)
                    pygame.draw.circle(surf, (*self.JAUNE_CLAIR, alpha), (r * 2, r * 2), r)
                    self.ecran.blit(surf, (centre_x - r * 2, centre_y - r * 2))
            
            pygame.draw.circle(self.ecran, self.JAUNE_CLAIR, (centre_x, centre_y), rayon + 6, 2)
            pygame.draw.circle(self.ecran, self.JAUNE, (centre_x, centre_y), rayon + 3, 2)
            pygame.draw.circle(self.ecran, self.JAUNE, (centre_x, centre_y), rayon)
            
            pygame.draw.circle(self.ecran, self.OR, (centre_x, centre_y), int(rayon * 0.5))
            pygame.draw.circle(self.ecran, self.BLANC, (centre_x, centre_y), int(rayon * 0.2))
    
    def dessiner_effet_survol(self):
        """Effet de survol elegant"""
        if self.case_survol and self.derniers_coups and self.case_survol in self.derniers_coups:
            i, j = self.case_survol
            x = self.marge + j * self.taille_case
            y = self.marge_haut + i * self.taille_case
            
            surf = pygame.Surface((self.taille_case, self.taille_case), pygame.SRCALPHA)
            surf.fill((255, 255, 255, 40))
            self.ecran.blit(surf, (x, y))
            
            rect = pygame.Rect(x, y, self.taille_case, self.taille_case)
            pygame.draw.rect(self.ecran, self.JAUNE, rect, 3)
    
    def redessiner_tout(self):
        if not self.dernier_plateau:
            return
        
        self.dessiner_fond_simple()
        self.dessiner_plateau_texture()
        self.dessiner_coordonnees_simples()
        self.dessiner_effet_survol()
        self.dessiner_coups_possibles_animes(self.derniers_coups)
        
        for i in range(8):
            for j in range(8):
                case = self.dernier_plateau.get_case(i, j)
                if case:
                    centre_x = self.marge + j * self.taille_case + self.taille_case // 2
                    centre_y = self.marge_haut + i * self.taille_case + self.taille_case // 2
                    self.dessiner_pion_elegant(centre_x, centre_y, case)
        
        self.mettre_a_jour_particules()
        
        if self.derniers_comptes:
            self.afficher_score_interne(self.derniers_comptes)
        
        if self.dernier_message:
            self.afficher_message_interne(self.dernier_message)
        
        pygame.display.flip()
    
    def afficher_plateau(self, plateau, coups_possibles=None):
        if self.dernier_plateau:
            for i in range(8):
                for j in range(8):
                    ancien = self.dernier_plateau.get_case(i, j)
                    nouveau = plateau.get_case(i, j)
                    if ancien != nouveau and nouveau is not None:
                        centre_x = self.marge + j * self.taille_case + self.taille_case // 2
                        centre_y = self.marge_haut + i * self.taille_case + self.taille_case // 2
                        couleur = self.BLANC if nouveau == 'BLANC' else (100, 100, 100)
                        self.creer_particule(centre_x, centre_y, couleur)
        
        self.dernier_plateau = plateau
        self.derniers_coups = coups_possibles
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.VIDEORESIZE:
                self.calculer_dimensions()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11:
                    self.basculer_plein_ecran()
                    return
                elif event.key == pygame.K_ESCAPE and self.plein_ecran:
                    self.basculer_plein_ecran()
                    return
            elif event.type == pygame.MOUSEMOTION:
                x, y = event.pos
                if (self.marge <= x <= self.marge + 8 * self.taille_case and
                    self.marge_haut <= y <= self.marge_haut + 8 * self.taille_case):
                    col = (x - self.marge) // self.taille_case
                    ligne = (y - self.marge_haut) // self.taille_case
                    self.case_survol = (ligne, col)
                else:
                    self.case_survol = None
        
        self.redessiner_tout()
        self.horloge.tick(60)
    
    def afficher_score_interne(self, comptes):
        """Score simple et epure"""
        largeur, hauteur = self.ecran.get_size()
        y_score = self.marge_haut + 8 * self.taille_case + 25
        
        rect_score = pygame.Rect(self.marge, y_score, 
                                 8 * self.taille_case, 70)
        
        pygame.draw.rect(self.ecran, (40, 40, 45), rect_score, border_radius=8)
        
        decalage_y = y_score + rect_score.height // 2
        
        x_noir = self.marge + int(2 * self.taille_case)
        
        self.dessiner_pion_elegant(x_noir - 40, decalage_y, 'NOIR', 0.9)
        
        texte_noir = self.police.render(f"{comptes['NOIR']}", True, self.BLANC)
        self.ecran.blit(texte_noir, (x_noir + 10, decalage_y - 18))
        
        vs_texte = self.police.render("VS", True, (150, 150, 150))
        vs_rect = vs_texte.get_rect(center=(self.marge + 4 * self.taille_case, decalage_y))
        self.ecran.blit(vs_texte, vs_rect)
        
        x_blanc = self.marge + int(6 * self.taille_case)
        
        self.dessiner_pion_elegant(x_blanc - 40, decalage_y, 'BLANC', 0.9)
        
        texte_blanc = self.police.render(f"{comptes['BLANC']}", True, self.BLANC)
        self.ecran.blit(texte_blanc, (x_blanc + 10, decalage_y - 18))
    
    def afficher_score(self, comptes):
        self.derniers_comptes = comptes
        self.redessiner_tout()
    
    def afficher_message_interne(self, msg):
        """Message simple et net"""
        rect_msg = pygame.Rect(self.marge, 15, 8 * self.taille_case, 45)
        
        pygame.draw.rect(self.ecran, (40, 40, 45), rect_msg, border_radius=8)
        
        texte = self.police.render(msg, True, self.BLANC)
        rect_texte = texte.get_rect(center=rect_msg.center)
        self.ecran.blit(texte, rect_texte)
    
    def afficher_message(self, msg):
        self.dernier_message = msg
        self.redessiner_tout()
    
    def demander_coup(self):
        self.coup_selectionne = None
        
        while self.coup_selectionne is None:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.VIDEORESIZE:
                    self.calculer_dimensions()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F11:
                        self.basculer_plein_ecran()
                    elif event.key == pygame.K_ESCAPE and self.plein_ecran:
                        self.basculer_plein_ecran()
                elif event.type == pygame.MOUSEMOTION:
                    x, y = event.pos
                    if (self.marge <= x <= self.marge + 8 * self.taille_case and
                        self.marge_haut <= y <= self.marge_haut + 8 * self.taille_case):
                        col = (x - self.marge) // self.taille_case
                        ligne = (y - self.marge_haut) // self.taille_case
                        self.case_survol = (ligne, col)
                    else:
                        self.case_survol = None
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    if (self.marge <= x <= self.marge + 8 * self.taille_case and
                        self.marge_haut <= y <= self.marge_haut + 8 * self.taille_case):
                        col = (x - self.marge) // self.taille_case
                        ligne = (y - self.marge_haut) // self.taille_case
                        self.coup_selectionne = (ligne, col)
                        return self.coup_selectionne
            
            self.redessiner_tout()
            self.horloge.tick(60)
        
        return None
    
    def fermer(self):
        pygame.quit()