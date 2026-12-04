def mettre_a_jour_voiture(car, entrees, terrain, dt):
    """ Actualise les commandes et la physique de la voiture à chaque image du jeu.
    car : voiture à mettre à jour
    entrees : commandes du joueur (accélerer, freiner, tourner)
    terrain : sol sur lequel se trouve la voiture
    dt : temps écoulé depuis la dernière mise à jour """ 

 # Applique les commandes du joueur
    if entrees.get("accelerer", False):
        car.accelerate(terrain)
    if entrees.get("freiner", False):
        car.brake()
    if entrees.get("gauche", False):
        car.turn_left()
    if entrees.get("droite", False):
        car.turn_right()
# Calcule les frottements et la direction du déplacement
    car.apply_friction(terrain)
    car.update_direction(terrain)
    # Actualise la position et la durée du boost
    car.update_position() 
    car.avancer_minuteurs(dt)                