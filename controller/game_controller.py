import pygame
import sys

from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, GameState
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler

from view.Menu_principal import MenuPrincipal
from view.Menu_pause import MenuPause
from view.Menu_victoire import MenuVictoire
from view.Information import Information
from view.Menu_circuit import MenuCircuit
from model.car import CATALOGUE_VOITURES

class GameController:

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()

        self.model = GameModel()
        self.menu_circuit = MenuCircuit(self.model.circuits,CATALOGUE_VOITURES)
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()

        self.menu_principal = MenuPrincipal()
        self.menu_pause = MenuPause()
        self.menu_victoire = MenuVictoire()
        self.menu_information = Information()

        self.running = True

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000
            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event)

    def handle_keydown(self, event):
        state = self.model.state

        if state == GameState.MENU:
            choix = self.menu_principal.Navigation(event)

            if choix == "play":
                self.model.reinitialiser_choix_voitures()
                self.menu_circuit.etape = "circuit"
                self.menu_circuit.selected_index = 0
                self.model.state = GameState.SELECTION_CIRCUIT
            elif choix == "info":
                self.menu_information.selected_index = 0
                self.model.state = GameState.INFORMATION
            elif choix == "quit":
                self.quit()

        elif state == GameState.INFORMATION:
            choix = self.menu_information.Navigation(event)
            if choix == "menu":
                self.menu_principal.selected_index = 0
                self.model.state = GameState.MENU

        elif state == GameState.PAUSE:
            choix = self.menu_pause.Navigation(event)
            if choix == "resume":
                self.model.state = GameState.RACING
            elif choix == "menu":
                self.menu_principal.selected_index = 0
                self.model.state = GameState.MENU
            elif choix == "quit":
                self.quit()

        elif state == GameState.FIN:
            choix = self.menu_victoire.Navigation(event)
            
            if choix == "replay":
                self.model.load_circuit()
                self.model.state = GameState.RACING
            elif choix == "menu":
                self.menu_principal.selected_index = 0
                self.model.state = GameState.MENU
            elif choix == "quit":
                self.quit()

        elif state == GameState.RACING:
            if event.key == pygame.K_ESCAPE:
                self.menu_pause.selected_index = 0
                self.model.state = GameState.PAUSE
                
        elif state == GameState.SELECTION_CIRCUIT:

            choix = self.menu_circuit.Navigation(event)

            if choix == "menu":
                self.model.state = GameState.MENU

            elif choix == "start":

                self.model.indice_circuit = self.menu_circuit.circuit_choisi

                self.model.choix_voitures[0] = self.menu_circuit.voiture_j1
                self.model.choix_voitures[1] = self.menu_circuit.voiture_j2

                self.model.load_circuit()
                self.model.state = GameState.RACING

    def update(self, dt):
        if self.model.state != GameState.RACING:
            return

        inputs = self.input_handler.get_inputs()
        self.model.update(inputs["player1"], inputs["player2"], dt)

    def render(self):
        if self.model.state == GameState.MENU:
            self.menu_principal.Affichage(self.screen)

        elif self.model.state == GameState.INFORMATION:
            self.menu_information.Affichage(self.screen)

        elif self.model.state == GameState.RACING:
            self.view.draw(self.model)

        elif self.model.state == GameState.PAUSE:
            self.view.draw(self.model)
            self.menu_pause.Affichage(self.screen)
            
        elif self.model.state == GameState.SELECTION_CIRCUIT:
            self.menu_circuit.Affichage(self.screen)

        elif self.model.state == GameState.FIN:
            if self.model.course is not None:
                numero = self.model.course.vainqueur
                if numero is not None:
                    self.menu_victoire.vainqueur = "Joueur " + str(numero)

            self.menu_victoire.Affichage(self.screen)

        pygame.display.flip()

    def quit(self):
        self.running = False
        pygame.quit()
        sys.exit()
