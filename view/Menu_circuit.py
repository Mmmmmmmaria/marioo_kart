import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT,
    COLOR_PANEL, COLOR_PANEL_BORDER)


class MenuCircuit:

    def __init__(self, circuits, catalogue_voitures):
        self.circuits = circuits
        self.catalogue_voitures = catalogue_voitures
    
        self.selected_index = 0
        self.etape = "circuit"
        
        self.circuit_choisi = 0
        
        self.voiture_j1 = 0
        self.voiture_j2 = 1

        self.title_font = pygame.font.SysFont("Arial", 45, bold=True)
        self.option_font = pygame.font.SysFont("Arial", 27)
        self.info_font = pygame.font.SysFont("Arial", 18)

    def Navigation(self, event):

        if event.type != pygame.KEYDOWN:
            return None

        #choix du circuit :
      
        if self.etape == "circuit":

            if event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % len(self.circuits)

            elif event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % len(self.circuits)

            elif event.key == pygame.K_RETURN:
                self.circuit_choisi = self.selected_index
                self.etape = "voiture_j1"
                self.selected_index = self.voiture_j1

            elif event.key == pygame.K_ESCAPE:
                return "menu"

      
        #choix de la voiture du joueur 1 :
      
        elif self.etape == "voiture_j1":

            if event.key == pygame.K_LEFT or event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % len(self.catalogue_voitures)

            elif event.key == pygame.K_RIGHT or event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % len(self.catalogue_voitures)

            elif event.key == pygame.K_RETURN:
                self.voiture_j1 = self.selected_index
                self.etape = "voiture_j2"
                self.selected_index = self.voiture_j2

            elif event.key == pygame.K_ESCAPE:
                self.etape = "circuit"
                self.selected_index = 0

      
        # choix de la voiture du joueur 2 :
      
        elif self.etape == "voiture_j2":

            if event.key == pygame.K_LEFT or event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % len(self.catalogue_voitures)

                # Empêcher de choisir la voiture du joueur 1
                if self.selected_index == self.voiture_j1:
                    self.selected_index = (self.selected_index - 1) % len(self.catalogue_voitures)

            elif event.key == pygame.K_RIGHT or event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % len(self.catalogue_voitures)

                # Empêcher de choisir la voiture du joueur 1
                if self.selected_index == self.voiture_j1:
                    self.selected_index = (self.selected_index + 1) % len(self.catalogue_voitures)

            elif event.key == pygame.K_RETURN:
                self.voiture_j2 = self.selected_index
                return "start"

            elif event.key == pygame.K_ESCAPE:
                self.etape = "voiture_j1"
                self.selected_index = self.voiture_j1

        return None

    def Affichage(self, screen):

        screen.fill(COLOR_BG)

        if self.etape == "circuit":
            titre = "CHOIX DU CIRCUIT"
            elements = self.circuits

        elif self.etape == "voiture_j1":
            titre = "VOITURE DU JOUEUR 1"
            elements = self.catalogue_voitures

        else:
            titre = "VOITURE DU JOUEUR 2"
            elements = self.catalogue_voitures

        texte_titre = self.title_font.render(titre, True, COLOR_ACCENT)
        titre_rect = texte_titre.get_rect( center=(WINDOW_WIDTH // 2, 150))
        screen.blit(texte_titre, titre_rect)

        for i, element in enumerate(elements):

            y = 260 + i * 75
            rect = pygame.Rect(WINDOW_WIDTH // 2 - 230,y - 25,460,55)

            pygame.draw.rect(screen, COLOR_PANEL, rect,border_radius=10)

            couleur_bordure = (COLOR_ACCENT if i == self.selected_index
                else COLOR_PANEL_BORDER)

            pygame.draw.rect(screen, couleur_bordure, rect, 2,border_radius=10)

            # Récupération du nom
            if self.etape == "circuit":
                nom = getattr(element, "nom", str(element))
            else:
                nom = getattr(element, "nom", str(element))

            texte = self.option_font.render(nom, True, COLOR_TEXT)
            texte_rect = texte.get_rect(center=rect.center)
            screen.blit(texte, texte_rect)

        instructions = self.info_font.render(
            "Utilisez les fleches pour naviguer, la touche ENTREE pour valider et ECHAP pour revenir en arriere",
            True, COLOR_TEXT)

        instructions_rect = instructions.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 55))
        screen.blit(instructions, instructions_rect)
