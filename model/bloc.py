# jeu_de_course
from abc import ABC, abstractmethod #ABC permet de créer une classe abstraite (Bloc) /abstractmethod permet de déclarer une méthode obligatoire que les classes filles doivent implementer et l'adapter permet de rendre notre code plus organiser
from constants import FORCE_BLOC_BOOST, TILE_SIZE #force appliquée à la voiture lorsqu'elle passe sur un boost/  taille d'une case du circuit en pixels


class Bloc(ABC):
    """
    entrée : col, row
    sotie : crée un bloc avec sa position sans libelle
    traitement : d'apres la colonne et ligne permet de calculer la position du centre de la case 
    C'est la classe mère aux différents types de blocs : point de passage, ligne d'arrivée, boost et bloc de départ
    elle regroupe les info communesà tout les bloc pour eviter de les repeter dans les classe fille
    """
    nature = "bloc"
    libelle = "" # tex qui sera afficher dans le bloc et chaque classe fille peut définir son propre libellé

    def __init__(self, col, row):
        """
        initialise la position du bloc sur le circuit
        entrée : col, row
        sortie : initialise les attributs du bloc
        traitement : mémorise la position dans la grille et calcule les coordonnées du centre de la case en pixels
        """
        self.col = col
        self.row = row
        self.x = (col + 0.5) * TILE_SIZE # coordonnée horizontale du centre de la case en pixels,on ajoute 0.5 pour se placer au milieu de la case
        self.y = (row + 0.5) * TILE_SIZE  # coordonnée verticale du centre de la case en pixels

    @abstractmethod #le bloc définit ce qu'il fait quand une voiture entre sur sa case
    def a_l_entree(self, car, course):
        """
        définit l'action réalisée lorsqu'une voiture entre sur le bloc
        entrée : car, course
        sortie : dépend du type de bloc
        traitement : définir ce qui se passe lorsqu'une voiture arrive sur un bloc.selon le type de bloc elle peut modifier la voiture ou informer le gestionnaire de course
        """
        pass


class PointDePassage(Bloc):
    """
    entrée : col, row , indice,car, course
    sotie : rien
    traitement : initialise la position du checkpoint sur la grille,enregistre son numéro, puis le convertit en lettre pour faciliter l'affichage
    """
    nature = "point_de_passage"
    libelle = "C"

    def __init__(self, col, row, indice):
        """
        initialise un point de passage
        entrée : col, row, indice
        sortie : crée un checkpoint avec sa position et son numéro
        traitement : créer un point de passage sur le circuit.on lui donne sa colonne, sa ligne et son numéro.enregistre sa position et son indice pour pouvoir identifier le checkpoint pendant la course
        """
        super().__init__(col, row)
        self.indice = indice

    def a_l_entree(self, car, course):
        """
        Enregistre le franchissement du point de passage par la voiture
        entrée : car, course
        sortie : aucune valeur retournée
        traitement : transmet au gestionnaire de course le joueur,l'indice du checkpoint, sa position et le capde la voiture.
        """
        course.franchir_point_de_passage(car.joueur, self.indice, self.x, self.y, car.cap) # enregistre le point de passage


class LigneArrivee(Bloc):
    """
        entrée : car et course 
        sotie : rien juste le gestionnaire de course met à jour la progression ou vérifie si le joueur a terminé
        traitement:transmet le numéro du joueur au gestionnaire de course
    """

    nature = "arrivee"
    libelle = "F" # "L"

    def a_l_entree(self, car, course):
        """
        signale au gestionnaire de course que la voiture a franchi la ligne d'arrivée
        entrée : car, course
        sortie : aucune valeur retournée
        traitement : appelle la méthode de validation du tour pour le joueur concerné
        """
        course.franchir_ligne_arrivee(car.joueur) #pour valider un tour


class Boost(Bloc):
    """
        entrée : car et course 
        sotie : rien 
        traitement : appelle appliquer_boost() avec une force
    """

    nature = "boost"
    libelle = "B"
    def a_l_entree(self, car, course):
        """
        applique un boost à la voiture.
        entrée : car, course
        sortie : aucune valeur retournée
        traitement : transmet la force du boost à la voiture.
        """
        car.appliquer_boost(FORCE_BLOC_BOOST)


class BlocDepart(Bloc):
    """
        entrée : col,row,joueur 
        sotie : crée bloc de depart sans effet si la voiture passe 
        traitement : calcule la position de l'élément grâce au constructeur de la classe parente, enregistre son numéro, puis définit son libellé (« 1 » ou « 2 »)
        ce bloc sert à identifier la position de départ de chaque voiture
        sans effet particulier lorsque la voiture passe dessus
    """

    nature = "depart"

    def __init__(self, col, row, joueur):
        """
        initialise le bloc de départ d'un joueur

        entrée : col, row, joueur
        sortie : crée un bloc de départ avec sa position et son joueur
        traitement : initialise la position grâce à Bloc,
                     puis mémorise le joueur et son numéro d'affichage
        """
        super().__init__(col, row) # initialise la position du bloc grâce à la classe mère
        self.joueur = joueur # numéro du joueur associé à ce bloc de départ
        self.libelle = str(joueur) # le libellé correspond au numéro du joueur converti en texte Exemple : joueur 1 donne le libellé "1"

    def a_l_entree(self, car, course):
       pass # Le bloc de départ n'a pas d'effet particulier


_BLOCS_SIMPLES = {"L": LigneArrivee, "B": Boost} # permet de retrouver directement la classe à créer à partir du caractère lu dans le circuit. contrairement aux autre class il yas pas des info supplimentaire comme dans class BlocDepart on a joueur
# "L"  ligne d'arrivée.
# "B"  boost.


def creer_bloc(caractere, col, row):
    if caractere == ".":# si le caractère est ".", la case ne contient aucun bloc
        return None
    if caractere in ("1", "2"):  # si le caractère est "1" ou "2", on crée le bloc de départ du joueur correspondant
        return BlocDepart(col, row, int(caractere))
    if caractere == "a": # si le caractère est une lettre 'a' on crée un checkpoint
         return PointDePassage(col, row, 0)
    elif caractere == "b":
        return PointDePassage(col, row, 1)
    elif caractere == "c":
         return PointDePassage(col, row, 2)
    fabrique = _BLOCS_SIMPLES.get(caractere) #recherche la classe correspondant au caractère dans le dictionnaire
    if fabrique is None: # erreur si lettre indifinie 
        raise ValueError(f"Bloc inconnu : '{caractere}' (colonne {col}, ligne {row})")
    return fabrique(col, row)
