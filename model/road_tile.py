import pygame
from constants import TILE_SIZE
from model.terrain import Road, Grass, Dirt, Ice, Void


class RoadTile:
    """ Représente une case du circuit associée à un terrain."""

    def __init__(self, col: int, row: int, terrain = None):
        """ Initialise la position de la case et son terrain."""
        self.col = col
        self.row = row
        self.terrain = terrain if terrain is not None else Road()
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """ Crée et retourne l'image de la case selon son terrain."""
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        # récupérer la couleur définie dans terrain.py
        surface.fill(self.terrain.couleur)

        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        self.sprite = surface
        return self.sprite
