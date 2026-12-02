
import pygame

from constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_ACCENT,
    COLOR_PANEL,
    COLOR_PANEL_BORDER
)

'''Ce menu s'affiche lorsque l'un des joueur gagne la partie,
apres avoir annoncé la fin de la partie et le gagnant, il propose aux
aux joueurs de rejouer, d'aller au menu principal, ou bien de quitter le jeu'''

class MenuVictoire:
    
    # Constructeur :
    def __init__(self, vainqueur="Joueur 1"):
        '''le constructeur de cete classe, qui prend en argument le nom
        du vainqueur de la partie (ici "Joueur 1" est la valeur utilisée
        par défaut si aucun nom n'est transmis), crée les choix du menu
        victoire (rejouer, menu principal, et quitter) et l'option selectionné
        par le joueur, il definit egalement les police d'ecriture des different
        tsxt affiché '''

        #option du menu
        self.options = ["REJOUER", "MENU PRINCIPAL", "QUITTER"]

        #option sélectionné :
        self.selected_index = 0

        #nom du vainqueur
        self.vainqueur = vainqueur

        #polices des texte
        self.title_font = pygame.font.SysFont("Arial", 52, bold=True)
        self.winner_font = pygame.font.SysFont("Arial", 30, bold=True)
        self.option_font = pygame.font.SysFont("Arial", 25)
        self.info_font = pygame.font.SysFont("Arial", 18)

    # Navigation dans le menu
    def Navigation(self, event):

        #si le joueur n'a pas appuyé sur une touche
        if event.type != pygame.KEYDOWN:
            return None

        #remonter dans les choix
        if event.key == pygame.K_UP:

            self.selected_index = (self.selected_index - 1) % len(self.options)

        #descendre
        elif event.key == pygame.K_DOWN:

            self.selected_index = (self.selected_index + 1) % len(self.options)

        #valider le choix
        elif event.key == pygame.K_RETURN:
            #rejouer
            if self.selected_index == 0:
                return "replay"
            #menu principal
            elif self.selected_index == 1:
                return "menu"
            #quitter
            elif self.selected_index == 2:
                return "quit"

        return None

    # Affichage du menu de victoire :
    
    def Affichage(self, screen):
        '''la fonction d'affichage va afficher tous les éléments du menu tel que:
        Le fond, le titre, le sous-titre, les boutons, les instructions
        et cela en creeant la variable qui va contenir le texte+ la couleur du
        text en image avec "render" , puis en determinant la position dans
        la fenetre du menu avec "get_rect" et enfin en le dessinant avec "blit"
        '''
        #Fond du screen
        screen.fill(COLOR_BG)

        # Titre :
        
        #text+couleur
        title = self.title_font.render("FIN DE LA COURSE !", True, COLOR_ACCENT)
        #position dans la fenetre avec "get_rect":
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 150))
        #on dessine ce titre avec "blit"
        screen.blit(title, title_rect)

        # Affichage du vainqueur :
        winner_text = self.winner_font.render(self.vainqueur + " a gagne !",
            True,COLOR_TEXT)
        #position dans la fenetre
        winner_rect = winner_text.get_rect(center=(WINDOW_WIDTH // 2, 240))
        #on dessine ce titre avec "blit"
        screen.blit(winner_text, winner_rect)

        # Affichage des options :
        for i, option in enumerate(self.options):
            
            #definition des coordonnées de chaque bouton :
            
            x = WINDOW_WIDTH // 2   #milieu horizontale de la fenetre 
            y = 370 + i * 75   #position verticale du bouton

            #création du rectangle du bouton :
            rect = pygame.Rect(x - 180,y - 28,360,56)

            #fond du bouton
            pygame.draw.rect(screen,COLOR_PANEL,rect,border_radius=10)

            # Couleur de la bordure selon la sélection :
            
            #(quand le bouton est sélectionné sa bordure est plus epaisse et la
            # couleur est plu accentuée)

            #couleur du bouton
            border_color = (COLOR_ACCENT if i == self.selected_index
                else COLOR_PANEL_BORDER)

            #Bordure du bouton
            pygame.draw.rect(screen,border_color,rect,3 if i == self.selected_index
                else 2,border_radius=10)

            #couleur du texte (selon la sélection)
            text_color = (COLOR_ACCENT if i == self.selected_index
                else COLOR_TEXT)

            #création du texte :
            text = self.option_font.render(option, True, text_color)

            #Centrage du texte
            text_rect = text.get_rect(center=rect.center)

            #Affichage de ce texte
            screen.blit(text, text_rect)

        #instructions pour le joueur :
        
        instructions = self.info_font.render(
            "Utilisez les fleches pour naviguer et la touche ENTREE pour valider",
            True,COLOR_TEXT)
        # position
        instructions_rect = instructions.get_rect(center=(WINDOW_WIDTH // 2
            ,WINDOW_HEIGHT - 65))

        screen.blit(instructions, instructions_rect)
