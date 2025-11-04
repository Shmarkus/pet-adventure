"""
World - The game map
====================
Manages the tile grid, buildings, and walkable areas.
"""

from config.settings import *
from pygame import Rect
import random


class World:
    """
    The game world map.

    The map is a 2D grid of tiles:
    0 = Grass (walkable)
    1 = Wall (not walkable)
    2 = Road (walkable)
    3 = Building marker (special)
    """

    def __init__(self):
        # Create the map grid
        self.grid = self._create_map()

        # Track buildings (added in Phase 2)
        self.buildings = []

        # Decorative elements for visual variety
        self.bushes = []
        self.trees = []

    def _create_map(self):
        """
        Create the initial map layout.

        Returns a 2D list representing the map.
        """
        # Create empty grid (all grass)
        grid = [[0 for x in range(GRID_WIDTH)] for y in range(GRID_HEIGHT)]

        # Add border walls
        for x in range(GRID_WIDTH):
            grid[0][x] = 1              # Top wall
            grid[GRID_HEIGHT - 1][x] = 1  # Bottom wall

        for y in range(GRID_HEIGHT):
            grid[y][0] = 1              # Left wall
            grid[y][GRID_WIDTH - 1] = 1   # Right wall

        # Add grid road system with buildings BETWEEN roads

        # Horizontal roads (2 streets serving buildings)
        # North street (for north building entrances at y=5)
        for x in range(1, GRID_WIDTH - 1):
            grid[6][x] = 2

        # South street (for south building entrances at y=13)
        for x in range(1, GRID_WIDTH - 1):
            grid[12][x] = 2

        # Vertical roads (avenues) - buildings will be BETWEEN these
        # 4 avenues positioned so buildings fit between them
        avenue_x_positions = [4, 10, 15, 20]
        for avenue_x in avenue_x_positions:
            for y in range(1, GRID_HEIGHT - 1):
                grid[y][avenue_x] = 2

        return grid

    def is_walkable(self, tile_x, tile_y):
        """
        Check if a tile position is walkable.

        Args:
            tile_x: Tile X coordinate
            tile_y: Tile Y coordinate

        Returns:
            True if walkable, False otherwise
        """
        # Check bounds
        if tile_x < 0 or tile_x >= GRID_WIDTH:
            return False
        if tile_y < 0 or tile_y >= GRID_HEIGHT:
            return False

        # Check tile type
        tile = self.grid[tile_y][tile_x]

        # 0 = grass (walkable), 2 = road (walkable)
        # 1 = wall (not walkable)
        return tile in [0, 2]

    def get_tile_color(self, tile_type):
        """Get color for a tile type"""
        if tile_type == 0:
            return COLOR_GRASS
        elif tile_type == 1:
            return COLOR_WALL
        elif tile_type == 2:
            return COLOR_ROAD
        else:
            return COLOR_BLACK

    def add_building(self, building):
        """
        Add a building to the world.

        Args:
            building: A Building object
        """
        self.buildings.append(building)

        # Mark tile as non-walkable
        self.grid[building.tile_y][building.tile_x] = 3  # 3 = building

    def generate_bushes(self, count=25):
        """
        Generate decorative bushes on grass tiles.

        Args:
            count: Number of bushes to place (default: 25)
        """
        # Find all available grass tiles (not roads, walls, or buildings)
        available_tiles = []
        for y in range(1, GRID_HEIGHT - 1):
            for x in range(1, GRID_WIDTH - 1):
                if self.grid[y][x] == 0:  # Grass tile
                    available_tiles.append((x, y))

        # Randomly select positions for bushes
        if len(available_tiles) > count:
            bush_positions = random.sample(available_tiles, count)
        else:
            bush_positions = available_tiles

        # Store bush positions (tile coordinates)
        self.bushes = bush_positions

    def generate_trees(self, count=15):
        """
        Generate decorative trees on grass tiles.

        Args:
            count: Number of trees to place (default: 15)
        """
        # Find all available grass tiles (not roads, walls, or buildings)
        available_tiles = []
        for y in range(1, GRID_HEIGHT - 1):
            for x in range(1, GRID_WIDTH - 1):
                if self.grid[y][x] == 0:  # Grass tile
                    # Avoid positions already occupied by bushes
                    if (x, y) not in self.bushes:
                        available_tiles.append((x, y))

        # Randomly select positions for trees
        if len(available_tiles) > count:
            tree_positions = random.sample(available_tiles, count)
        else:
            tree_positions = available_tiles

        # Store tree positions (tile coordinates)
        self.trees = tree_positions

    def get_building_at_player(self, player):
        """
        Check if player is at any building entrance.

        Args:
            player: The player object

        Returns:
            Building if at entrance, None otherwise
        """
        for building in self.buildings:
            if building.is_player_at_entrance(player):
                return building
        return None

    def draw(self, screen):
        """
        Draw the world map and buildings.

        Args:
            screen: Pygame Zero screen object
        """
        # Draw each tile
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                tile_type = self.grid[y][x]
                color = self.get_tile_color(tile_type)

                # Calculate pixel position
                pixel_x = x * TILE_SIZE
                pixel_y = y * TILE_SIZE + Y_OFFSET

                # Draw tile
                screen.draw.filled_rect(
                    Rect(pixel_x, pixel_y, TILE_SIZE, TILE_SIZE),
                    color
                )

                # Draw grid lines (optional, helps see tiles)
                # screen.draw.rect(
                #     Rect(pixel_x, pixel_y, TILE_SIZE, TILE_SIZE),
                #     (0, 0, 0, 50)  # Semi-transparent black
                # )

        # Draw bushes (decorative elements on grass)
        for bush_x, bush_y in self.bushes:
            pixel_x = bush_x * TILE_SIZE
            pixel_y = bush_y * TILE_SIZE + Y_OFFSET
            screen.blit('bush', (pixel_x, pixel_y))

        # Draw trees (taller decorative elements)
        for tree_x, tree_y in self.trees:
            pixel_x = tree_x * TILE_SIZE
            pixel_y = tree_y * TILE_SIZE + Y_OFFSET
            screen.blit('tree', (pixel_x, pixel_y))

        # Draw buildings
        for building in self.buildings:
            building.draw(screen)
