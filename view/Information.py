import pygame

from constants import (WINDOW_WIDTH, WINDOW_HEIGHT,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_ACCENT,
    COLOR_PANEL,
    COLOR_PANEL_BORDER)


# Affichage des informations et des commandes du jeu

class Information:

    # Constructeur

    def __init__(self):
        '''le constructeur de la classe crée la variabe options qui permet au
        joueur de revenir au menu principal, ce choix est ensuite
        stocké dans selected_index, on choisi egalement la tailles et la police
        des differentes ecritures du menu'''

        # Les options permettent de revenir au menu principal
        self.options = ["RETOUR AU MENU"]
        self.selected_index = 0

        #polices et taille des text
        self.title_font = pygame.font.SysFont("Arial", 48, bold=True)
        self.option_font = pygame.font.SysFont("Arial", 25)
        self.info_font = pygame.font.SysFont("Arial", 21)

    # Gérer les déplacements et la sélection :

    def Navigation(self, event):

        '''Cette fonction permet au joueur de naviguer dans le menu
        information et de revenir au menu principal, (en appuyant sur enter
        ou bien sur la touche esc)
        ici appuiyer sur les autre touche ne mene à rien'''

        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_UP, pygame.K_DOWN):
            self.selected_index = 0

        elif event.key == pygame.K_RETURN:
            return "menu"

        elif event.key == pygame.K_ESCAPE:
            return "menu"

        return None

    # Afficher les informations sur le jeu :

    def Affichage(self, screen):
        
        '''cette fonction va dessiner tous les éléments du menu tel que:
        Le fond, le titre, le bouton retour, les instructions (les commandes
        des deux joueurs)
        '''
        #screen
        screen.fill(COLOR_BG)

        # Titre :

        #text du titre+couleur
        title = self.title_font.render("COMMENT JOUER ?", True, COLOR_ACCENT)
        #position dans la fenetre avec "get_rect":
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 90))
        #dessin du titre avec "blit"
        screen.blit(title, title_rect)

        #Panneau des commandes :
        
        #creation du paneau avec "Rect"
        panel = pygame.Rect(WINDOW_WIDTH // 2 - 330, 145, 700, 300)
        
        #dessin du paneau :

        #interieur du paneau
        pygame.draw.rect(screen, COLOR_PANEL, panel, border_radius=10)
        #contour du paneau
        pygame.draw.rect(screen, COLOR_PANEL_BORDER, panel, 2,border_radius=10)

        # Commandes du joueur 1 :
        
        #creation de l'image du text
        player1 = self.info_font.render("JOUEUR 1", True, COLOR_ACCENT)
        #dessiner cette image
        screen.blit(player1, (panel.x + 35, panel.y + 25))

        controls1 = [
            "Z ou W : accelerer",
            "S : freiner / reculer",
            "Q ou A : tourner a gauche",
            "D : tourner a droite",
            "ESPACE : utiliser un objet"]
        
        #dessiner les commandes du joueur 1(en parcourant controls1)
        for i, control in enumerate(controls1):
            #creation de l'image du text
            text = self.info_font.render(control, True, COLOR_TEXT)
            #dessiner cette image
            screen.blit(text, (panel.x + 35, panel.y + 65 + i * 32))

        # Commandes du joueur 2 :
        
        #creation de l'image du text
        player2 = self.info_font.render("JOUEUR 2", True, COLOR_ACCENT)
        #dessiner cette image
        screen.blit(player2, (panel.x + 355, panel.y + 25))

        controls2 = [
            "Fleche haut : accelerer",
            "Fleche bas : freiner / reculer",
            "Fleche gauche : tourner a gauche",
            "Fleche droite : tourner a droite",
            "ENTREE : utiliser un objet"]
        
        #dessiner les commandes du joueur 1(en parcourant controls2)
        for i, control in enumerate(controls2):
            #creation de l'image du text
            text = self.info_font.render(control, True, COLOR_TEXT)
            #dessiner cette image
            screen.blit(text, (panel.x + 355, panel.y + 65 + i * 32))

        # Bouton retour :

        #Prcourir les options du menu
        for i, option in enumerate(self.options):

            #definition des coordonnées de bouton
            x = WINDOW_WIDTH // 2
            y = 510
            #créer le rectangle du bouton
            rect = pygame.Rect(x - 160, y - 30, 320, 60)
            #dessiner le fond du bouton
            pygame.draw.rect(screen, COLOR_PANEL, rect, border_radius=10)

            #Dessiner la bordure du bouton :
            #(quand le bouton est sélectionné sa bordure est plus epaisse et a
            #une autre couleur)
            pygame.draw.rect(screen,COLOR_ACCENT if i == self.selected_index
                else COLOR_PANEL_BORDER,rect,3 if i == self.selected_index
                else 2,border_radius=10)

            #creation de l'image du texte
            text = self.option_font.render(option, True, COLOR_ACCENT)
            #centrer le texte du bouton dans le bouton
            text_rect = text.get_rect(center=rect.center)
            #dessiner l'image du texte
            screen.blit(text, text_rect)

        # Instructions :

        #creation de l'image graphique du texte 
        instructions = self.info_font.render(
            "Appuyez sur ENTREE ou ECHAP pour revenir au menu",
            True, COLOR_TEXT)
        #Determiner l'emplacement de cette image
        instructions_rect = instructions.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 30))
        #dessinr l'image
        screen.blit(instructions, instructions_rect)
