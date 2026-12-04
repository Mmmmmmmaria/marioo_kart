import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)

class FicheVoiture :
     """ Définit les caractéristiques d'un modèle de voiture."""

     def __init__(self, nom, dessin, couleur, accent, acceleration, maniabilite, aerodynamisme):
        """ Initialise les caractéristiques du modèle."""
        self.nom = nom
        self.dessin = dessin
        self.couleur = couleur
        self.accent = accent
        self.acceleration = acceleration
        self.maniabilite = maniabilite
        self.aerodynamisme = aerodynamisme


CATALOGUE_VOITURES = [FicheVoiture("Rouge", "classique", (220, 50, 50), (255, 200, 200), 1.2, 0.8, 0.997),
                                FicheVoiture("Bleu", "sport", (50, 100, 220), (255, 255, 255), 0.9, 1.2, 0.993),
                                FicheVoiture("Vert", "buggy", (40, 170, 80), (255, 240, 120), 0.9, 1.25, 0.995),
                                FicheVoiture("Jaune", "coin", (240, 200, 40), (40, 40, 50), 1.05, 1.0, 0.995)]     

class Car:
    """ Représente une voiture et gère son comportement physique."""

    def __init__(self, joueur, fiche, x, y, cap = 0.0):
        """ Initialise la voiture, sa position et ses paramètres."""
        self.joueur = joueur
        self.fiche = fiche
        self.x = x
        self.y = y 
        self.speed: float = 0.0
        self.angle = 0.0
        self.cap = cap
        self.move_angle = self.angle
        self.sprite = self.build_sprite()
        self.est_en_boost = False
        self.temps_boost = 0.0

    def appliquer_boost(self, force):
        """ Augmente temporairement la vitesse de la voiture."""
        self.speed += force
        self.est_en_boost = True
        self.temps_boost = 1.0

    def avancer_minuteurs(self, dt):
        """ Actualise la durée restante du boost."""

        if self.est_en_boost :
            self.temps_boost -= dt

            if self.temps_boost <= 0:
                self.temps_boost = 0
                self.est_en_boost = False        

    # rendre car.cap et car.angle compatibles
    @property
    def cap(self) :
        """ Renvoie l'orientation (cap) de la voiture en radians.""" 
        return math.radians(90 - self.angle)
    @cap.setter
    def cap(self, valeur):
        """ Convertit le cap en degrés."""
        self.angle = 90 - math.degrees(valeur)


    def accelerate(self, terrain) -> None:
        """ Accélère selon la voiture et le terrain."""

        self.speed += CAR_ACCELERATION * self.fiche.acceleration * terrain.traction

    def update_position(self) -> None:
        """ Calcule la nouvelle position à partir de la vitesse et de la direction."""
        angle_rad = math.radians(self.move_angle)
        self.x += self.speed * math.sin(angle_rad)
        self.y -= self.speed * math.cos(angle_rad)

    def build_sprite(self) -> pygame.Surface:
        """ Dessine la voiture selon son modèle et sa couleur."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)

        w, h = CAR_WIDTH, CAR_HEIGHT

        if self.fiche.nom == "Rouge":

        # Voiture sportive : carrosserie allongée
           pygame.draw.rect(surf, self.fiche.couleur, (2, 0, w - 4, h), border_radius=5)

        # Pare-brise
           pygame.draw.rect(surf, (180, 220, 245), (w // 4, h // 5, w // 2, h // 4), border_radius=2)

        else:
        # Voiture compacte : carrosserie différente
          pygame.draw.polygon(surf, self.fiche.couleur,
            [(w // 4, 0), (3 * w // 4, 0),
             (w, h // 4), (w, 3 * h // 4),
             (3 * w // 4, h), (w // 4, h),
             (0, 3 * h // 4), (0, h // 4)])

        # Pare-brise 
        pygame.draw.rect(surf, (180, 220, 245), (w // 5, h // 4, 3 * w // 5, h // 4), border_radius=2)

        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """ Retourne l'image de la voiture orientée selon son angle."""
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect

    def brake (self) :
        """ Permet de freiner ou de reculer progressivement."""

        if self.speed > 0:
            # freinage lorsque la voiture avance
            self.speed = max(0, self.speed - CAR_ACCELERATION *2)
        else :
            # marche arrière    
            self.speed -= CAR_ACCELERATION * 0.3

    def apply_friction(self, terrain):
        """ Applique les frottements qui ralentissent la voiture."""
        self.speed *= self.fiche.aerodynamisme # Résistance de l'air
        self.speed *= terrain.friction # Frottement du terrain  

    def turn_left(self):
        """ tourne vers la gauche."""
        self.angle -= 5 * self.fiche.maniabilite

    def turn_right(self):
        """ tourne vers la droite."""
        self.angle += 5 * self.fiche.maniabilite   

    def update_direction (self, terrain):
        """ Adapte la direction du déplacement à l'adhérence du terrain."""
        difference = self.angle - self.move_angle
        self.move_angle += difference * terrain.grip ** 2   

    def teleporter_vers (self, x, y, cap):
        """ Replace la voiture à une position donnée et annule sa vitesse."""
        self.x = x
        self.y = y    
        self.cap = cap
        self.move_angle = self.angle
        self.speed = 0
