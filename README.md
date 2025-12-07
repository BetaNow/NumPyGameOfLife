# Conway's Game of Life - NumPy Optimized

A high-performance Python implementation of Conway's Game of Life. This project utilizes NumPy for vectorized grid
calculations and Pygame for rendering, allowing for efficient processing of cellular automata rules even at higher grid
resolutions.

<p align="center">
    <img src="assets/screenshot.png" alt="Game Screenshot" width="400px">
</p>

## 🚀 Features:

* **High Performance:** Uses NumPy vectorization (`np.roll`) to calculate neighbor states instantly without slow nested loops.
* **Interactive:** Draw cells directly onto the grid with your mouse while the simulation runs or is paused.
* **Real-time Controls:** Pause, resume, and reset the grid instantly.
* **Customizable:** Easily tweak colors, grid dimensions, and simulation speed.
* **Toroidal Grid:** Edges wrap around (e.g., a glider going off the right side appears on the left).

## 🛠️ Prerequisites:

To run this project, you need Python installed along with the following libraries:

* `numpy`
* `pygame`

## 📦 Installation:

1.  **Clone the repository** (or download the files):
    ```bash
    git clone [https://github.com/BetaNow/NumPyGameOfLife](https://github.com/BetaNow/NumPyGameOfLife)
    cd game-of-life-numpy
    ```

2.  **Install dependencies:**
    ```bash
    pip install numpy pygame
    ```

## 🎮 Usage:
Run the main script to start the simulation:
```bash
+-------------------+------------------------------------------+
| Key / Action	    | Function                                 |
| SPACE	            | Pause / Resume the simulation            |
| R	                | Reset the grid (Randomizes cells)        |
| Left Mouse Click  | Draw/Revive cells at the cursor location |
| Close Window	    | Quit the application                     |
+-------------------+------------------------------------------+
```

## ⚙️ Configuration:
You can modify settings.py to change the look and feel of the simulation:
```python
# Window Dimensions
WIDTH = 800
HEIGHT = 800

# Grid Resolution (Higher = smaller cells)
GRID_SIZE = 100

# Simulation Speed
FPS = 10

# Colors (R, G, B)
COLOR_BG = (10, 10, 10)  # Background Color
COLOR_CELL = (0, 255, 128)  # Alive Cell Color
```

## 📂 Project Structure:

- main.py: The entry point of the application.
- display.py: Handles the Pygame window, user input, and rendering. It uses pygame.surfarray for fast pixel
  manipulation.
- engine.py: Contains the core logic.init_grid: Generates the initial random state.compute_next_frame: Applies the rules
  of Life using NumPy bitwise operations.
- settings.py: Stores global configuration constants.

## 📝 The Algorithm:

This implementation avoids standard Python loops for calculating neighbors. Instead, it uses numpy.roll to shift the
entire grid matrix in 8 directions (N, S, E, W, NE, NW, SE, SW). These shifted matrices are summed to calculate the
neighbor count for every cell in parallel.