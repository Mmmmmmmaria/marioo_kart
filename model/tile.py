# jeu_de_course
from model.terrain import Terrain

class Tile:
    """
    classe représentant une case du circuit de course

    Chaque case possède :
    - une position dans le circuit (colonne et ligne) 
    - un type de terrain (route,herbe...)
    - un bloc placé sur cette case

    La classe Tile permet de construire le circuit case par case
    """
    
    def __init__(self, col, row, terrain, bloc=None):
        self.col = col          
        self.row = row          
        self.terrain = terrain  
        self.bloc = bloc      