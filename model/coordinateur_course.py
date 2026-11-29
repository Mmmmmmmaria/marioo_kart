# jeu_de_course
"""gère la progression des joueurs, les tours, les points de passage et le vainqueur"""
from dataclasses import dataclass, field #pour simplifier la création d'une classe de données __init__

@dataclass
class ProgressionJoueur:
    tours_faits: int = 0  
    points_de_passage: set = field(default_factory=set) #points de passage de chaque joueur set pour eviter les doublement si on passe deux fois dans le meme passage
    derniere_position: tuple = (0.0, 0.0, 0.0)
    temps_tours: list = field(default_factory=list)
    temps_arrivee: float = None


class CoordinateurCourse:
    def __init__(self, tours, nb_points_de_passage):
        """
        Entrées : tours nécessaires pour gagner / nb_points_de_passage 
        Fonctionnement :initialise les informations générales de la course
        Sortie :rien
        """
        self.tours = tours
        self.nb_points_de_passage = nb_points_de_passage
        self.progression = {}  # Informations de tous les joueurs
        self.vainqueur = None  # Aucun vainqueur au départ
        self.terminee = False  # La course pas terminer
        self.ecoule = 0.0  

    def avancer_chrono(self, dt):
        """
        Entrée : dt : temps écoulé 
        Fonctionnement :ajoute dt au chronomètre si la course n'est pas terminée
        Sortie :rien modif dt
        """
        if not self.terminee:
            self.ecoule += dt

    def enregistrer_voiture(self, joueur, x, y, cap):
        """
        Entrées : joueur /x, y : position de départ de la voiture /cap : orientation de la voiture
        Fonctionnement :Crée la progression du joueur et enregistre sa position de départ comme première position de retour
        Sortie :rien. Ajoute le joueur dans self.progression
        """
        self.progression[joueur] = ProgressionJoueur(derniere_position=(x, y, cap))

    def franchir_point_de_passage(self, joueur, indice, x, y, cap):
        """
        Entrées : joueur /x, y : position de départ de la voiture /cap : orientation de la voiture
        Fonctionnement :ajoute le point passer à la progression du joueur et enregistre sa nouvelle position de retour
        Sortie :rien.modif les info de joueur
        """
        if self.terminee:
            return
        info = self.progression[joueur]
        info.points_de_passage.add(indice)
        info.derniere_position = (x, y, cap)

    def franchir_ligne_arrivee(self, joueur):
        """
        Entrée :joueur qui passe la ligne_arrivee
        Fonctionnement :vérifie que tous les points de passage sont franchis,
            Si oui ajoute un tour terminé et enregistre le temps
            Si le nombre de tours demandé est atteint il est le vainqueur
        Sortie :True : le tour validé /False : le tour pas validé 
        """
        info = self.progression[joueur]
        if self.terminee or len(info.points_de_passage) < self.nb_points_de_passage:
            return False
        info.tours_faits += 1
        info.points_de_passage.clear()
        info.temps_tours.append(self.ecoule)
        if info.tours_faits >= self.tours:
            info.temps_arrivee = self.ecoule
            self.vainqueur = joueur
            self.terminee = True

        return True

    def position_dernier_point_de_passage(self, joueur):
        """
        Entrée :joueur
        Fonctionnement :la dernière position enregistrée
        Sortie :un tuple (x, y, cap).
        """
        return self.progression[joueur].derniere_position

    def tours_faits(self, joueur):
        """
        Entrée :joueur 
        Fonctionnement :le nombre de tours terminés par le joueur
        Sortie : entier du nombre de tours
        """
        return self.progression[joueur].tours_faits

    def points_de_passage_franchis(self, joueur):
        """
        Entrée :joueur
        Fonctionnement :compte les points de passage franchi pendant le tour actuel
        Sortie :nombre de points franchis
        """
        return len(self.progression[joueur].points_de_passage)
