import numpy as np


def init_grid (size: int) -> np.ndarray:
    """
    Return a random grid of 0 or 1 of size `size`

    :param size: The size of the grid
    :return: A numpy array of size `size`
    """
    return np.random.choice([0, 1], size=(size, size), p=[.9, .1])


def count_neighbors (grid: np.ndarray) -> np.ndarray:
    """
    Count the neighbors of each cell in the grid

    :param grid: The grid of cells
    :return: The neighbors of each cell
    """
    N = np.roll(grid, -1, axis=0)  # North
    S = np.roll(grid, 1, axis=0)  # South
    W = np.roll(grid, 1, axis=1)  # West
    E = np.roll(grid, -1, axis=1)  # East

    NW = np.roll(N, 1, axis=1)
    NE = np.roll(N, -1, axis=1)
    SW = np.roll(S, 1, axis=1)
    SE = np.roll(S, -1, axis=1)

    return N + S + W + E + NW + NE + SW + SE


def compute_next_frame (grid: np.ndarray) -> np.ndarray:
    """
    Compute the next frame from the grid
    For more info on the rules check the wiki: https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life

    :param grid: The grid of cells
    :return: The next frame
    """
    neighbors = count_neighbors(grid)

    # Rule 1: Dead or alive cell with 3 neighbors became alive
    birth = (neighbors == 3)

    # Rule 2: The cell needs to be alive and has two neighbors
    survive = (grid == 1) & (neighbors == 2)

    # The new grid is the combination of both (OR logics)
    # If birth is True OR survive is True, the cell will be 1
    new_grid = birth | survive
    return new_grid.astype(int)
