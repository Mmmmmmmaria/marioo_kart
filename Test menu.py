
import pygame

from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS
from view.Menu_principal import MenuPrincipal
from view.Menu_pause import MenuPause
from view.Menu_victoire import MenuVictoire
from view.Information import Information

pygame.init()

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

clock = pygame.time.Clock()

#menus
menu_principal = MenuPrincipal()
menu_pause = MenuPause()
menu_victoire = MenuVictoire("Joueur 1")
information=Information()

#menu actuel
menu_actuel = "victoire"

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if menu_actuel == "principal":

                choix = menu_principal.Navigation(event)

                if choix == "quit":
                    running = False

                elif choix == "play":
                    menu_actuel = "pause"
                    
                elif choix == "info":
                    menu_actuel = "information"                

            elif menu_actuel == "pause":

                choix = menu_pause.Navigation(event)

                if choix == "resume":
                    menu_actuel = "principal"

                elif choix == "menu":
                    menu_actuel = "principal"
                    
                elif choix == "quit":
                    running = False                    

            elif menu_actuel == "victoire":

                choix = menu_victoire.Navigation(event)

                if choix == "quit":
                    running = False

                elif choix == "menu":
                    menu_actuel = "principal"

                elif choix == "replay":
                    menu_actuel = "pause"
                    
            elif menu_actuel == "information":
            
                choix = information.Navigation(event)

                if choix == "menu":
                    menu_actuel = "principal"

                    
    # Affichage du menu:
    if menu_actuel == "principal":
        menu_principal.Affichage(screen)

    elif menu_actuel == "pause":
        menu_pause.Affichage(screen)

    elif menu_actuel == "victoire":
        menu_victoire.Affichage(screen)
        
    elif menu_actuel == "information":
        information.Affichage(screen)
        
    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()
