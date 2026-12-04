
import pygame

'''
MAPPING = {
    pygame.K_UP:     "accelerate",
}


class InputHandler:

    def __init__(self):
        self.mapping = MAPPING

    def get_inputs(self) -> dict:
        keys = pygame.key.get_pressed()
        p = {action: False for action in self.mapping.values()}

        for key, action in self.mapping.items():
            if keys[key]:
                p[action] = True

        return p
'''

class InputHandler:
    '''Gestion des commandes clavier des deux joueurs.'''

    def get_inputs(self) -> dict:
        keys = pygame.key.get_pressed()

        player1 = {
            "accelerer": keys[pygame.K_z] or keys[pygame.K_w],
            "freiner": keys[pygame.K_s],
            "gauche": keys[pygame.K_a] or keys[pygame.K_q],
            "droite": keys[pygame.K_d],
            "utiliser_objet": keys[pygame.K_SPACE]
        }

        player2 = {
            "accelerer": keys[pygame.K_UP],
            "freiner": keys[pygame.K_DOWN],
            "gauche": keys[pygame.K_LEFT],
            "droite": keys[pygame.K_RIGHT],
            "utiliser_objet": keys[pygame.K_RETURN]
        }

        return {
            "player1": player1,
            "player2": player2
        }
