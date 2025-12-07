import numpy as np
import pygame
import settings
import engine


class GameOfLifeApp:
    def __init__ (self) -> None:
        """
        The game of life app constructor
        """
        pygame.init()
        self.screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
        pygame.display.set_caption("Conway's Game of Life - NumPy Optimized")
        self.clock = pygame.time.Clock()
        self.running = True
        self.paused = False

        # Initialization of the grid from the engine
        self.grid = engine.init_grid(settings.GRID_SIZE)

    def handle_input (self) -> None:
        """
        Handles input from the user
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:  # Pause game (Space Bar)
                    self.paused = not self.paused
                elif event.key == pygame.K_r:  # Reset game (R key)
                    self.grid = engine.init_grid(settings.GRID_SIZE)

            # Draw with the mouse (left click)
            if pygame.mouse.get_pressed()[0]:
                x, y = pygame.mouse.get_pos()
                # Conversion of pixel click to grid
                scale_x = settings.WIDTH // settings.GRID_SIZE
                scale_y = settings.HEIGHT // settings.GRID_SIZE
                self.grid[x // scale_x, y // scale_y] = 1

    def draw (self) -> None:
        """
        Draws the game screen
        """
        # Creation of a temp surface
        surf = pygame.Surface((settings.GRID_SIZE, settings.GRID_SIZE))

        # Creation of the pixel array (RGB)
        rgb_array = np.zeros((settings.GRID_SIZE, settings.GRID_SIZE, 3), dtype=np.uint8)
        rgb_array[:] = settings.COLOR_BG

        # We change the color of the lives cell
        rgb_array[self.grid == 1] = settings.COLOR_CELL

        # Fast copie of the numpy array to surface
        pygame.surfarray.blit_array(surf, rgb_array)

        # Scale to the required size
        pygame.transform.scale(surf, (settings.WIDTH, settings.HEIGHT), self.screen)

        pygame.display.flip()

    def run (self) -> None:
        while self.running:
            self.handle_input()

            if not self.paused:
                self.grid = engine.compute_next_frame(self.grid, settings.CURRENT_RULE)

            self.draw()
            self.clock.tick(settings.FPS)

        pygame.quit()
