# jeu_de_course
from constants import DUREE_COMPTE_A_REBOURS, GameState
from model.car import CATALOGUE_VOITURES, Car
from model.physique_voiture import mettre_a_jour_voiture
from model.circuit import Circuit
from model.chargeur_circuits import lister_circuits, charger_circuit
from model.coordinateur_course import CoordinateurCourse


class GameModel:
    """
    class principale permet de charger le circuit, placer les deux voitures,gérer le choix des voitures, le compte à rebours et le chrono
    elle met également à jour les voitures pendant la course  et vérifie si un joueur termine la course ou sort du circuit
    """

    def __init__(self):
        self.state: str = GameState.MENU ## état actuel du jeu : menu, course ou fin
        self.circuit: Circuit | None = None #aucun circuit n'est encore chargé
        self.voitures: list[Car] = []  # liste qui contient les deux voitures des joueurs
        self.course: CoordinateurCourse | None = None #objet qui gère la progression et le déroulement de la course qui era créé après le chargement du circuit
        self.compte_a_rebours: float = 0.0 #temps restant avant le début de la course
        self._cases_courantes: dict = {} #permet de déclencher un bloc uniquement quand la voiture entre dans une nouvelle case
        self.chemins_circuits: list[str] = lister_circuits() #récupère les chemins de tous les circuits disponibles
        self.circuits: list[Circuit] = [charger_circuit(path) for path in self.chemins_circuits] #charge les circuits disponibles à partir de leurs fichiers
        self.indice_circuit: int = 0 #premier circuit de la liste
        self.choix_voitures: list[int] = [0, 1] #choix de voitures Le joueur 1 commence avec la voiture 0 et le joueur 2 avec la voiture 1
        self.voitures_pretes: list[bool] = [False, False] # indique si chaque joueur a confirmé son choix de voiture,False signifie que le joueur n'est pas encore prêt

    
    def changer_circuit(self, delta: int) -> None: ## Passe au circuit suivant ou précédent
        self.indice_circuit += delta #change l'indice selon la direction : suivant (+1) ou précédent (-1)
        if self.indice_circuit >= len(self.circuits):#si on dépasse le dernier circuit, on revient au premier
             self.indice_circuit = 0
        elif self.indice_circuit < 0:# si on recule avant le premier circuit, on revient au dernier"
            self.indice_circuit = len(self.circuits) - 1

    def reinitialiser_choix_voitures(self) -> None:
        #les deux joueurs doivent confirmer à nouveau leur voiture
        self.voitures_pretes = [False, False]

    def changer_voiture(self, joueur: int, delta: int) -> None:
        if self.voitures_pretes[joueur - 1]: #si le joueur a confirmé son choix, il ne peut plus changer
         return
        self.choix_voitures[joueur - 1] += delta #passe à la voiture suivante ou précédente
        if self.choix_voitures[joueur - 1] >= len(CATALOGUE_VOITURES): #si on dépasse la dernière voiture, on revient à la première
         self.choix_voitures[joueur - 1] = 0
        elif self.choix_voitures[joueur - 1] < 0: #si on recule avant la première voiture, on revient à la dernière
            self.choix_voitures[joueur - 1] = len(CATALOGUE_VOITURES) - 1

    def valider_voiture(self, joueur: int) -> bool:
        if self.voitures_pretes[joueur - 1]: # change l'état du joueur : prêt ou pas prêt
         self.voitures_pretes[joueur - 1] = False
        else:
            self.voitures_pretes[joueur - 1] = True
        if self.voitures_pretes[0] and self.voitures_pretes[1]: # vérifie si les deux joueurs sont prêts
            return True

        return False

    def load_circuit(self) -> None:
        """
        Entrées : rien (self représente l'objet créé)
        Sortie : rien. initialise circuit et les données
        Fonctionnement :charge le circuit json ,et place ensuite les deux voitures sur leurs positions de départ 
        """
        self.circuit = charger_circuit(self.chemins_circuits[self.indice_circuit]) #charge le circuit correspondant à l'indice sélectionné
        self.course = CoordinateurCourse(self.circuit.tours, self.circuit.nb_points_de_passage) #crée le gestionnaire de course avec le nombre de tours et le nombre de points de passage du circuit
        self._cases_courantes = {} #réinitialise les cases occupées par les voitures
        self.compte_a_rebours = DUREE_COMPTE_A_REBOURS # initialise le compte à rebours avant le dép
        self.spawn_cars() #crée les deux voitures et les place sur leurs positions de départ

    def spawn_cars(self) -> None:
        """
        Entrées : rien
        Sortie : rien. créées les deux voitures self.voitures
        Fonctionnement :parcourt les deux joueurs et récupère la voiture choisie et crée chaque voiture à sa position de départ
        et enregistre ensuite sa position et sa case
        """
        self.voitures = []
        for joueur in (1, 2):
            fiche = CATALOGUE_VOITURES[self.choix_voitures[joueur - 1]] #récupère les caractéristiques de la voiture choisie par le joueu
            x, y, cap = self.circuit.positions_depart[joueur] #récupère la position de départ et l'orientation de la voiture
            self.voitures.append(Car(joueur, fiche, x, y, cap)) # crée la voiture et l'ajoute à la liste des voitures
            self.course.enregistrer_voiture(joueur, x, y, cap) # enregistre la position initiale de la voiture dans la course
            self._cases_courantes[joueur] = self.circuit.get_tile_at_pixel(x, y) # mémorise la case occupée par la voiture au départ

    def update(self, entrees_j1: dict, entrees_j2: dict, dt: float) -> None:
        """
        Entrées :entrees_j1/entrees_j2: commandes des joueurs /dt 
        Sortie :rien. met à jour l'état du jeu et les voitures
        Fonctionnement :vérifie que le circuit est chargé,et les positions des deux voitures selon leurs commandes.
        et quand la course est terminée, l'état du jeu passe à FIN
        """
        if self.state != GameState.RACING or self.circuit is None:#vérifie que le jeu est en course et qu'un circuit est chargé
            return
        if self.compte_a_rebours > 0.0:# vérifie si le compte à rebours est encore en cours
            self.compte_a_rebours = max(0.0, self.compte_a_rebours - dt) # diminue le temps restant sans descendre en dessous de zéro
            return # attend la fin du compte à rebours avant de lancer les déplacements
        self.course.avancer_chrono(dt)# met à jour le chronomètre de la course
        for car, entrees in zip(self.voitures, (entrees_j1, entrees_j2)): # associe les commandes de chaque joueur à sa voiture
                                                                        # zip() permet de parcourir les voitures et leurs commandes ensembl
            self._mettre_a_jour_voiture(car, entrees, dt)#met à jour le déplacement et vérifie la case de la voiture
        if self.course.terminee: #la course est terminée fin
            self.state = GameState.FIN

    def _mettre_a_jour_voiture(self, car: Car, entrees: dict, dt: float) -> None:
        """
        Entrées :car (Car) /entrees (commandes)/dt 
        Sortie :rien. modifie la voiture et les données de la course
        Fonctionnement :met à jour la physique de la voiture (les minuteurs sont gérés dans mettre_a_jour_voiture) et vérifie la case occupée par la voiture. si elle tombe dans le vide elle retourne au dernier
            point de passage.et si elle entre dans une nouvelle case contenant un bloc et déclenché sont effet
        """
        mettre_a_jour_voiture(car, entrees, self.circuit.terrain_en(car.x, car.y), dt) # met à jour la vitesse, la direction et la position de la voiture
        tile = self.circuit.get_tile_at_pixel(car.x, car.y) # récupère la case située sous la position actuelle de la voiture
        if tile is None or tile.terrain.est_vide: # vérifie si la voiture est sortie du circuit ou se trouve dans le vide
            self._retour_point_de_passage(car)#retourne au dernier point de passage
            return
        # bloc déclenche qu'à l'entrée dans sa case
        if tile is not self._cases_courantes.get(car.joueur):
            self._cases_courantes[car.joueur] = tile # met à jour la dernière case occupée par cette voiture
            if tile.bloc is not None: # vérifie si la nouvelle case contient un bloc
                tile.bloc.a_l_entree(car, self.course) # déclenche l'effet du bloc (boost, checkpoint ou arrivée)

    def _retour_point_de_passage(self, car: Car) -> None:
        """
        Entrées :car(Car):voiture qui est tombée dans le vide
        Sortie :rien. modifie la position de la voiture
        Fonctionnement :récupère le dernier point de passage et téléporte la voiture à cette position 
            et mise à jour la case occupée par la voiture après son retour
        """
        x, y, cap = self.course.position_dernier_point_de_passage(car.joueur) # récupère les coordonnées et l'orientation du dernier checkpoint enregistré pour le joueur concerné
        car.teleporter_vers(x, y, cap)#deplacer vers son dernier point de passage
        self._cases_courantes[car.joueur] = self.circuit.get_tile_at_pixel(x, y)  # met à jour la case occupée après la téléportation
