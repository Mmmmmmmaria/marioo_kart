import pygame
import sys
from constants import (WINDOW_WIDTH, WINDOW_HEIGHT, FPS,GameState)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler
from view.Menu_principal import MenuPrincipal
from view.Menu_pause import MenuPause
from view.Menu_victoire import MenuVictoire
from view.Information import Information


class GameController:

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True
        self.menu_principal = MenuPrincipal()
        self.menu_pause = MenuPause()
        self.menu_victoire = MenuVictoire()
        self.menu_information = Information()

    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(FPS) / 1000

            self.handle_events()
            self.update(dt)
            self.render()

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:

        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.RACING:
        
            if key == pygame.K_ESCAPE:
                self.model.state = GameState.PAUSE

    def handle_menu_key(self, key: int) -> None:
        if key == pygame.K_RETURN:
            self.model.load_circuit()
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.quit()

    def update(self, dt: float) -> None:

        if self.model.state != GameState.RACING:
            return

        inputs = self.input_handler.get_inputs()

        self.model.update(inputs["player1"], inputs["player2"],dt)
'''
    def apply_input(self, car, player_input) -> None:
        if player_input['accelerate']:
            car.accelerate()
'''
    def render(self) -> None:
        self.view.draw(self.model)

    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
