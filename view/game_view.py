
import math
import pygame

from constants import (
    TILE_SIZE, LARGEUR_CARTE, HAUTEUR_CARTE, WINDOW_WIDTH, WINDOW_HEIGHT,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    COULEUR_ATTENUEE, COULEUR_J1, COULEUR_J2, COULEUR_OK, COULEUR_GRILLE,
    GameState
)
from model.game_model import GameModel
from model.car import CATALOGUE_VOITURES


class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)            # blocs, titres
        self.petite_police = pygame.font.SysFont("Arial", 18)   # bandeau du bas
        self.grande_police = pygame.font.SysFont("Arial", 80, bold=True)  # compte à rebours
        self._sprites_terrain: dict = {}   # une image par type de terrain (créée une seule fois)

    def draw(self, model: GameModel) -> None:
        self.screen.fill(COLOR_BG)
        if model.state in (GameState.RACING, GameState.PAUSE):
            self._draw_racing(model)

    # afficher un texte (centré, ou aligné à gauche / droite)
    
    def _texte(self, texte, police, couleur, centre=None, gauche=None, droite=None):
        surf = police.render(texte, True, couleur)
        rect = surf.get_rect()
        if centre is not None:
            rect.center = centre
        elif gauche is not None:
            rect.midleft = gauche
        elif droite is not None:
            rect.midright = droite
        self.screen.blit(surf, rect)

    # case de terrain : couleur du terrain + contour de 2 px
    def _sprite_terrain(self, terrain) -> pygame.Surface:
        if terrain.code not in self._sprites_terrain:
            surf = pygame.Surface((TILE_SIZE, TILE_SIZE))
            surf.fill(terrain.couleur)
            pygame.draw.rect(surf, COULEUR_GRILLE, surf.get_rect(), 2)
            self._sprites_terrain[terrain.code] = surf
        return self._sprites_terrain[terrain.code]


    # detecte quand le joueur a-t-il franchi ce point de passage
    def _franchi(self, model, joueur: int, indice: int) -> bool:
        if model is None or model.course is None:
            return False
        return indice in model.course.progression[joueur].points_de_passage

    def draw_circuit(self, circuit, model=None) -> None:
        for row_idx, row in enumerate(circuit.grid):
            for col_idx, tile in enumerate(row):
                self.screen.blit(self._sprite_terrain(tile.terrain),
                                 (col_idx * TILE_SIZE, row_idx * TILE_SIZE))
                if tile.bloc is not None:
                    self._draw_bloc(tile.bloc, col_idx, row_idx, model)

    #les bloc sur le circuit: arrivée, boost, point de passage, départ

    def _draw_bloc(self, bloc, col: int, row: int, model: GameModel) -> None:
        rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)

        # ligne d'arrivée
        if bloc.nature == "arrivee":
            pygame.draw.line(self.screen, (255, 255, 255),
                             (rect.centerx, rect.top), (rect.centerx, rect.bottom), 4)

        # Boost 
        elif bloc.nature == "boost":
            pygame.draw.rect(self.screen, COLOR_ACCENT, rect.inflate(-12, -12), border_radius=6)
            self._texte(bloc.libelle, self.font, (40, 40, 50), centre=rect.center)

        # Point de passage 
        elif bloc.nature == "point_de_passage":
            pygame.draw.rect(self.screen, COULEUR_ATTENUEE, rect.inflate(-4, -4), 2)

            f1 = self._franchi(model, 1, bloc.indice)
            f2 = self._franchi(model, 2, bloc.indice)

            # numéro : gris, puis rouge / bleu / vert quand des joueurs sont passés
            if f1 and f2:
                couleur_num = COULEUR_OK
            elif f1:
                couleur_num = COULEUR_J1
            elif f2:
                couleur_num = COULEUR_J2
            else:
                couleur_num = COULEUR_ATTENUEE
            self._texte(str(bloc.indice + 1), self.font, couleur_num, centre=rect.center)

            # petits carrés : vide = pas encore franchi, plein = franchi
            for joueur, couleur, dx in ((1, COULEUR_J1, 8), (2, COULEUR_J2, TILE_SIZE - 16)):
                repere = pygame.Rect(rect.x + dx, rect.y + 6, 8, 8)
                franchi = self._franchi(model, joueur, bloc.indice)
                pygame.draw.rect(self.screen, couleur, repere, 0 if franchi else 1)

        # Départ 
        elif bloc.nature == "depart":
            couleur = COULEUR_J1 if bloc.joueur == 1 else COULEUR_J2
            pygame.draw.rect(self.screen, couleur, rect.inflate(-10, -10), 2)
            self._texte(bloc.libelle, self.font, couleur, centre=rect.center)
    # Course : circuit, blocs, voitures, bandeau, compte à rebours
    def _draw_racing(self, model: GameModel) -> None:
        if model.circuit is None:
            return
        self.draw_circuit(model.circuit, model)
        for car in model.voitures:
            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)
        self._draw_hud(model)
        self._draw_compte_a_rebours(model)

    # affichage d'avancement dans un bandeau en bas de cirucuit : voiture, tour actuel / total, points de passage, chrono
    def _draw_hud(self, model: GameModel) -> None:
        hud = pygame.Rect(0, HAUTEUR_CARTE, LARGEUR_CARTE, WINDOW_HEIGHT - HAUTEUR_CARTE)
        pygame.draw.rect(self.screen, COLOR_PANEL, hud)
        pygame.draw.line(self.screen, COLOR_PANEL_BORDER, hud.topleft, hud.topright, 2)
        course = model.course
        cy = hud.centery

        for joueur, couleur, gauche in ((1, COULEUR_J1, 15), (2, COULEUR_J2, LARGEUR_CARTE - 235)):
            nom = CATALOGUE_VOITURES[model.choix_voitures[joueur - 1]].nom
            self._texte(f"J{joueur} ({nom})", self.petite_police, couleur, gauche=(gauche, cy - 14))

            # tour en cours = tours terminés + 1 (sans dépasser le total)
            tour = min(course.tours_faits(joueur) + 1, course.tours)
            self._texte(
                f"Tour {tour}/{course.tours}  "
                f"Pts {course.points_de_passage_franchis(joueur)}/{course.nb_points_de_passage}",
                self.petite_police, COLOR_TEXT, gauche=(gauche, cy + 14))

        minutes = int(course.ecoule // 60)
        secondes = course.ecoule % 60
        self._texte(f"{minutes:02d}:{secondes:05.2f}", self.font, COLOR_ACCENT,
                    centre=(LARGEUR_CARTE // 2, cy))
    def _draw_compte_a_rebours(self, model: GameModel) -> None:
        if model.state != GameState.RACING:
            return
        centre = (LARGEUR_CARTE // 2, HAUTEUR_CARTE // 2)
        if model.compte_a_rebours > 0.0:
            self._texte(str(math.ceil(model.compte_a_rebours)), self.grande_police,
                        COLOR_ACCENT, centre=centre)
        elif model.course.ecoule < 0.8:
            self._texte("GO !", self.grande_police, COULEUR_OK, centre=centre)

    
