import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT,
    COLOR_PANEL, COLOR_PANEL_BORDER, COLOR_PLAYER1, COLOR_PLAYER2)
from model.car import Car
from view.game_view import GameView
from constants import LARGEUR_CARTE, HAUTEUR_CARTE

'''Menu de préparation de la course :
1) choix du circuit 
2) choix de la voiture du joueur 1
3) choix de la voiture du joueur 2 
'''


class MenuCircuit:
    def __init__(self, circuits, catalogue_voitures):
        self.circuits = circuits
        self.catalogue_voitures = catalogue_voitures
        self.selected_index = 0
        self.etape = "circuit"
        self.circuit_choisi = 0
        self.voiture_j1 = 0
        self.voiture_j2 = 1
        self.title_font = pygame.font.SysFont("Arial", 40, bold=True)
        self.option_font = pygame.font.SysFont("Arial", 27)
        self.info_font = pygame.font.SysFont("Arial", 18)
        self.petit_font = pygame.font.SysFont("Arial", 15, bold=True)
        # surface hors écran sur laquelle on dessine le circuit comme en course
        self._surface_apercu = pygame.Surface((LARGEUR_CARTE, HAUTEUR_CARTE))
        self._vue_apercu = GameView(self._surface_apercu)
        self._cache_apercus = {}
        # un sprite agrandi par voiture du catalogue 
        self.sprites = [pygame.transform.rotozoom(Car(0, fiche, 0, 0).sprite, 0, 2.6)
                        for fiche in catalogue_voitures]

    def commencer(self):
        '''Remet le menu à l'étape 1 '''
        self.etape = "circuit"
        self.selected_index = self.circuit_choisi

    def Navigation(self, event):
        if event.type != pygame.KEYDOWN:
            return None
        nb_voitures = len(self.catalogue_voitures)
        # choix du circuit :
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

        # choix de la voiture du joueur 1 :

        elif self.etape == "voiture_j1":
            if event.key == pygame.K_LEFT or event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % nb_voitures
            elif event.key == pygame.K_RIGHT or event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % nb_voitures
            elif event.key == pygame.K_RETURN:
                self.voiture_j1 = self.selected_index
                self.etape = "voiture_j2"
                # le joueur 2 ne peut pas avoir la même voiture que le joueur 1
                self.selected_index = self.voiture_j2
                if self.selected_index == self.voiture_j1:
                    self.selected_index = (self.selected_index + 1) % nb_voitures
            elif event.key == pygame.K_ESCAPE:
                self.etape = "circuit"
                self.selected_index = self.circuit_choisi

        # choix de la voiture du joueur 2 :

        elif self.etape == "voiture_j2":
            if event.key == pygame.K_LEFT or event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % nb_voitures
                # empêcher de choisir la voiture du joueur 1
                if self.selected_index == self.voiture_j1:
                    self.selected_index = (self.selected_index - 1) % nb_voitures
            elif event.key == pygame.K_RIGHT or event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % nb_voitures
                # empêcher de choisir la voiture du joueur 1
                if self.selected_index == self.voiture_j1:
                    self.selected_index = (self.selected_index + 1) % nb_voitures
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
        titre_rect = texte_titre.get_rect(center=(WINDOW_WIDTH // 2, 60))
        screen.blit(texte_titre, titre_rect)
        # liste des choix (à gauche)
        for i, element in enumerate(elements):
            y = 180 + i * 75
            rect = pygame.Rect(30, y - 25, 250, 55)
            pygame.draw.rect(screen, COLOR_PANEL, rect, border_radius=10)
            selectionne = (i == self.selected_index)
            pygame.draw.rect(screen, COLOR_ACCENT if selectionne else COLOR_PANEL_BORDER,
                             rect, 3 if selectionne else 2, border_radius=10)
            nom = getattr(element, "nom", str(element)).strip()
            # voiture déjà prise par le joueur 1 : grisée à l'étape 3
            prise = (self.etape == "voiture_j2" and i == self.voiture_j1)
            texte = self.option_font.render(nom + ("  (J1)" if prise else ""), True,
                                            (110, 110, 120) if prise else COLOR_TEXT)
            screen.blit(texte, texte.get_rect(center=rect.center))
        # aperçu (à droite)
        zone = pygame.Rect(300, 120, 470, 420)
        pygame.draw.rect(screen, COLOR_PANEL, zone, border_radius=12)
        pygame.draw.rect(screen, COLOR_PANEL_BORDER, zone, 2, border_radius=12)
        if self.etape == "circuit":
            self._apercu_circuit(screen, zone, self.circuits[self.selected_index])
        else:
            couleur = COLOR_PLAYER1 if self.etape == "voiture_j1" else COLOR_PLAYER2
            self._apercu_voiture(screen, zone, self.selected_index, couleur)
        instructions = self.info_font.render(
            "Fleches : naviguer    ENTREE : valider    ECHAP : retour",
            True, COLOR_TEXT)
        instructions_rect = instructions.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 35))
        screen.blit(instructions, instructions_rect)

    def _apercu_circuit(self, screen, zone, circuit):
        """exactement le dessin de la course (cases, points de passage,
        arrivée, boosts, voitures au départ), réduit pour tenir dans le cadre"""
        cle = (circuit.nom, self.voiture_j1, self.voiture_j2)
        if cle not in self._cache_apercus:
            self._surface_apercu.fill(COLOR_BG)
            self._vue_apercu.draw_circuit(circuit)
            for joueur, indice in ((1, self.voiture_j1), (2, self.voiture_j2)):
                x, y, cap = circuit.positions_depart[joueur]
                voiture = Car(joueur, self.catalogue_voitures[indice], x, y, cap)
                surf, rect = voiture.get_rotated_sprite()
                self._surface_apercu.blit(surf, rect)
            largeur = zone.width - 30
            hauteur = largeur * HAUTEUR_CARTE // LARGEUR_CARTE
            self._cache_apercus[cle] = pygame.transform.smoothscale(
                self._surface_apercu, (largeur, hauteur))
        apercu = self._cache_apercus[cle]
        screen.blit(apercu, (zone.x + 15, zone.y + 15))

        infos = f"{circuit.tours} tours  -  {circuit.nb_points_de_passage} points de passage"
        t = self.info_font.render(infos, True, COLOR_TEXT)
        screen.blit(t, t.get_rect(center=(zone.centerx, zone.y + 15 + apercu.get_height() + 30)))

    def _apercu_voiture(self, screen, zone, indice, couleur):
        fiche = self.catalogue_voitures[indice]
        circuit = self.circuits[self.circuit_choisi]
        rappel = self.info_font.render(f"Circuit : {circuit.nom.strip()}", True, COLOR_TEXT)
        screen.blit(rappel, (zone.x + 20, zone.y + 15))
        sprite = self.sprites[indice]
        screen.blit(sprite, sprite.get_rect(center=(zone.x + 120, zone.y + 220)))
        nom = self.option_font.render(f"{fiche.nom}  ({fiche.dessin})", True, fiche.couleur)
        screen.blit(nom, nom.get_rect(center=(zone.x + 120, zone.y + 340)))

        stats = [("Acceleration", fiche.acceleration / 1.3),("Maniabilite", fiche.maniabilite / 1.3),("Vitesse de pointe", (fiche.aerodynamisme - 0.99) / 0.01 * 0.8 + 0.2)]
        for i, (libelle, valeur) in enumerate(stats):
            y = zone.y + 140 + i * 70
            t = self.info_font.render(libelle, True, COLOR_TEXT)
            screen.blit(t, (zone.x + 250, y))
            fond = pygame.Rect(zone.x + 250, y + 28, 190, 16)
            pygame.draw.rect(screen, COLOR_PANEL_BORDER, fond, border_radius=7)
            rempli = fond.copy()
            rempli.width = int(fond.width * max(0.05, min(1.0, valeur)))
            pygame.draw.rect(screen, couleur, rempli, border_radius=7)
