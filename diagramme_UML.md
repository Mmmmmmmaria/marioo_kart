# Game Controller :
-----------------------------------------
             GameController
-----------------------------------------
- screen : pygame.Surface
- clock : pygame.time.Clock
- model : GameModel
- view : GameView
- input_handler : InputHandler
- menu_principal : MenuPrincipal
- menu_circuit : MenuCircuit
- menu_pause : MenuPause
- menu_victoire : MenuVictoire
- menu_information : Information
- running : bool
-----------------------------------------
+ run()
+ handle_events()
+ handle_keydown(event)
+ update(dt)
+ render()
+ quit()
-----------------------------------------

# Input Handler :


-----------------------------------------
             InputHandler
-----------------------------------------
-----------------------------------------
+ get_inputs() : dict
-----------------------------------------

# GameModel :

-----------------------------------------
               GameModel
-----------------------------------------
- state : str
- circuit : Circuit
- voitures : list[Car]
- course : CoordinateurCourse
- compte_a_rebours : float
- _cases_courantes : dict
- chemins_circuits : list[str]
- circuits : list[Circuit]
- indice_circuit : int
- choix_voitures : list[int]
- voitures_pretes : list[bool]
-----------------------------------------
+ changer_circuit(delta)
+ reinitialiser_choix_voitures()
+ changer_voiture(joueur, delta)
+ valider_voiture(joueur)
+ load_circuit()
+ spawn_cars()
+ update(entrees_j1, entrees_j2, dt)
- _mettre_a_jour_voiture(car, entrees, dt)
- _retour_point_de_passage(car)
-----------------------------------------

# Circuit :

-----------------------------------------
                 Circuit
-----------------------------------------
- nom : str
- grid : list[list[Tile]]
- tours : int
- nb_points_de_passage : int
- positions_depart : dict
- rows : int
- cols : int
-----------------------------------------
+ get_tile(col, row)
+ get_tile_at_pixel(px, py)
+ pixel_width()
+ pixel_height()
+ terrain_en(px, py)
-----------------------------------------


# Tile :


-----------------------------------------
                  Tile
-----------------------------------------
- col : int
- row : int
- terrain : Terrain
- bloc : Bloc
-----------------------------------------


# Terrain :

-----------------------------------------
                 Terrain
-----------------------------------------
- grip : float
- traction : float
- friction : float
- est_vide : bool
-----------------------------------------



# FicheVoiture :

-----------------------------------------
              FicheVoiture
-----------------------------------------
- nom : str
- dessin : str
- couleur : tuple
- accent : tuple
- acceleration : float
- maniabilite : float
- aerodynamisme : float
-----------------------------------------



# Car :

## Car :

-----------------------------------------
                   Car
-----------------------------------------
- joueur : int
- fiche : FicheVoiture
- x : float
- y : float
- speed : float
- angle : float
- cap : float
- move_angle : float
- sprite : pygame.Surface
- est_en_boost : bool
- temps_boost : float
-----------------------------------------
+ appliquer_boost(force)
+ avancer_minuteurs(dt)
+ accelerate(terrain)
+ update_position()
+ build_sprite()
+ get_rotated_sprite()
+ brake()
+ apply_friction(terrain)
+ turn_left()
+ turn_right()
+ update_direction(terrain)
+ teleporter_vers(x, y, cap)
-----------------------------------------


## FicheVoiture :

-----------------------------------------
              FicheVoiture
-----------------------------------------
- nom : str
- dessin : str
- couleur : tuple
- accent : tuple
- acceleration : float
- maniabilite : float
- aerodynamisme : float
-----------------------------------------


# Bloc :

## Bloc :

-----------------------------------------
                  Bloc
-----------------------------------------
+ nature : str
+ libelle : str
- col : int
- row : int
- x : float
- y : float
-----------------------------------------
+ a_l_entree(car, course)
----------------------------------------


## PointDePassage :

-----------------------------------------
            PointDePassage
-----------------------------------------
+ nature : str
+ libelle : str
- indice : int
-----------------------------------------
+ a_l_entree(car, course)
-----------------------------------------


## LigneArrivee :

-----------------------------------------
             LigneArrivee
-----------------------------------------
+ nature : str
+ libelle : str
-----------------------------------------
+ a_l_entree(car, course)
-----------------------------------------

## Boost :

-----------------------------------------
                  Boost
-----------------------------------------
+ nature : str
+ libelle : str
-----------------------------------------
+ a_l_entree(car, course)
-----------------------------------------

## BlocDepart :

-----------------------------------------
               BlocDepart
-----------------------------------------
+ nature : str
- joueur : int
+ libelle : str
-----------------------------------------
+ a_l_entree(car, course)
-----------------------------------------


# Coordinateur_Course :

## ProgressionJoueur :

-----------------------------------------
            ProgressionJoueur
-----------------------------------------
- tours_faits : int
- points_de_passage : set
- derniere_position : tuple
- temps_tours : list
- temps_arrivee : float
-----------------------------------------


## CoordinateurCourse :

-----------------------------------------
          CoordinateurCourse
-----------------------------------------
- tours : int
- nb_points_de_passage : int
- progression : dict
- vainqueur : int
- terminee : bool
- ecoule : float
-----------------------------------------
+ avancer_chrono(dt)
+ enregistrer_voiture(joueur, x, y, cap)
+ franchir_point_de_passage(joueur, indice, x, y, cap)
+ franchir_ligne_arrivee(joueur)
+ position_dernier_point_de_passage(joueur)
+ tours_faits(joueur)
+ points_de_passage_franchis(joueur)
-----------------------------------------

# Game_View :

-----------------------------------------
                GameView
-----------------------------------------
- screen : pygame.Surface
- font : pygame.font.Font
-----------------------------------------
+ draw(model)
- _draw_menu(model)
- _draw_racing(model)
-----------------------------------------

# Menu_Principal :

-----------------------------------------
             MenuPrincipal
-----------------------------------------
- options : list
- selected_index : int
- title_font : Font
- option_font : Font
- info_font : Font
-----------------------------------------
+ Navigation(event)
+ Affichage(screen)
-----------------------------------------

# Menu_Circuit :

-----------------------------------------
              MenuCircuit
-----------------------------------------
- circuits : list
- catalogue_voitures : list
- selected_index : int
- etape : str
- circuit_choisi : int
- voiture_j1 : int
- voiture_j2 : int
- title_font : Font
- option_font : Font
- info_font : Font
-----------------------------------------
+ Navigation(event)
+ Affichage(screen)
-----------------------------------------

# Menu_Pause :

-----------------------------------------
               MenuPause
-----------------------------------------
- options : list
- selected_index : int
- title_font : Font
- option_font : Font
- info_font : Font
-----------------------------------------
+ Navigation(event)
+ Affichage(screen)
-----------------------------------------

# Menu_Victoire :

-----------------------------------------
              MenuVictoire
-----------------------------------------
- options : list
- selected_index : int
- vainqueur : str
- title_font : Font
- winner_font : Font
- option_font : Font
- info_font : Font
-----------------------------------------
+ Navigation(event)
+ Affichage(screen)
-----------------------------------------

# Information :

-----------------------------------------
               Information
-----------------------------------------
- options : list
- selected_index : int
- title_font : Font
- option_font : Font
- info_font : Font
-----------------------------------------
+ Navigation(event)
+ Affichage(screen)
-----------------------------------------




