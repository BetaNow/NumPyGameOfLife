# Dimension of the window
WIDTH = 800
HEIGHT = 800

# The dimension of the grid
GRID_SIZE = 100

# Colors (R, G, B)
COLOR_BG = (10, 10, 10)  # Dark background
COLOR_CELL = (0, 255, 128)  # Green "Cyberpunk"

# Speed
FPS = 10

# Games rules
RULES = {
    'Conway': {
        'birth': [3],
        'survive': [2, 3]
    },
    'HighLife': {
        'birth': [3, 6],  # The '6' adds the "replicator" ability
        'survive': [2, 3]
    },
    'Day & Night': {
        'birth': [3, 6, 7, 8],
        'survive': [3, 4, 6, 7, 8]
    }
}

# Select the active rule here
CURRENT_RULE = RULES['HighLife']
