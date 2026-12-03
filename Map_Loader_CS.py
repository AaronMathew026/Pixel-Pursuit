import pygame
import pytmx
import tkinter
from tkinter import *
from tkinter import messagebox
## https://www.youtube.com/watch?v=N6xqCwblyiw&t=4647s -- "A guide to level creation with Tiled [ + how to use it with pygame ]"
##https://stackoverflow.com/questions/613183/how-do-i-sort-a-dictionary-by-value
class load_tilemap: # this class will be used to manage each map
    def __init__(self, file, player=None):
        tilemap = pytmx.load_pygame(file, pixelalpha=True)
        self.width = tilemap.width * tilemap.tilewidth # grabs the total width of the map   
        self.height = tilemap.height * tilemap.tileheight # grabs the total height of the map
        self.tmx_mapdata = tilemap # grabs the tilemap data
        self.collision_tiles = [] # creates an empty list for collision tiles
        self.player = player # grabs the player object
        print("Initialising Tilemap")   
        self.unmoveable_tiles = self.grab_unmoveable_tiles() # grabs the unmoveable tiles
        self.moveable_tiles = self.grab_map_layout() # grabs the moveable tiles

    def render_tilemap(self, surface):
        for layer in self.tmx_mapdata.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer): # checks whether the layer is a tile layer
                for x, y, gid in layer: # iterates through each tile in the layer, grabbing the x, y and gid
                    
                    tile = self.tmx_mapdata.get_tile_image_by_gid(gid) #  for each tile it grabs the image of the tile
                    if tile:
                        surface.blit(tile, (x * self.tmx_mapdata.tilewidth, y * self.tmx_mapdata.tileheight)) # blits the tile onto surface based on coordinates

    def create_map(self):
        
        surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA) # creates a base screen
        self.render_tilemap(surface)# passes through that surface into the tilemap render
        return surface

    def P_collision_check(self, player_rect,collision):
        player_tile_x = int(player_rect.centerx // self.tmx_mapdata.tilewidth)
        player_tile_y = int(player_rect.centery // self.tmx_mapdata.tileheight) 

        # Check if player coordinates are within map boundaries
        if (player_tile_x < 0 or player_tile_x >= self.tmx_mapdata.width or 
            player_tile_y < 0 or player_tile_y >= self.tmx_mapdata.height):
            return -1  # Out of bounds
        # cycles through each level in the tmx map
        for layer in self.tmx_mapdata.visible_layers:
            # checks whether the layer is visible
            if isinstance(layer, pytmx.TiledTileLayer):
                # Check if the layer has the 'collision' property set to True
                if layer.properties.get('collision', False):  # Default to False
                    for x, y, gid in layer:
                    # for each induvidual tile
                        if not gid:
                            continue  # Skip empty tiles
                        
                        # Create a rect for the tile for collision check
                        tile_rect = pygame.Rect(
                            x * self.tmx_mapdata.tilewidth,
                            y * self.tmx_mapdata.tileheight,
                            self.tmx_mapdata.tilewidth,
                            self.tmx_mapdata.tileheight,
                        )

                        # Check for collision
                        if tile_rect.colliderect(player_rect):
                            #print(f"Tile Coordinates: ({x}, {y})")
                            #print(f"Player Coordinates: ({player_tile_x}, {player_tile_y})")
                            return True  # Collision detected

        return False  # no collision

    def E_collision_check(self,enemy_rect):
        enemy_tile_x = enemy_rect.x // self.tmx_mapdata.tilewidth
        enemy_tile_y = enemy_rect.y // self.tmx_mapdata.tileheight
        
        # Check if enemy coordinates are within map boundaries
        if (enemy_tile_x < 0 or enemy_tile_x >= self.tmx_mapdata.width or 
            enemy_tile_y < 0 or enemy_tile_y >= self.tmx_mapdata.height):
            return -1  # Out of bounds
            
        for layer in self.tmx_mapdata.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                # Access tile GID
                gid = layer.data[enemy_tile_y][enemy_tile_x]
                if gid:
#                    print("ENEMY is on tile with GID:", gid)  # Print GID
                    return gid  # Return GID if the tile exists

        return None  # Return None if no tile exists
    
    def bullet_collision_check(self, bullet_rect):
        bullet_tile_x = bullet_rect.x // self.tmx_mapdata.tilewidth
        bullet_tile_y = bullet_rect.y // self.tmx_mapdata.tileheight
        
        # Check if bullet coordinates are within map boundaries
        if (bullet_tile_x < 0 or bullet_tile_x >= self.tmx_mapdata.width or 
            bullet_tile_y < 0 or bullet_tile_y >= self.tmx_mapdata.height):
            return -1  #JIC OUT OF RANGE
        
        for layer in self.tmx_mapdata.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                # Access tile GID
                gid = layer.data[bullet_tile_y][bullet_tile_x]
                if gid:
                    return gid
        return None

    def grab_map_layout(self,):
        map_layout =  []
        try:
            layers = self.tmx_mapdata.get_layer_by_name("FloorMap") # grabs the layer with that FloorMap layer name
            for x,y,surf in layers.tiles():
                
                map_layout.append([x,y]) # appens each tile into a tuple containning the map layout
            return map_layout
        except Exception:
            messagebox.showinfo(title="infosys",message = "Error loading map")
            exit   
        
    def grab_start_position(self,):
        unmoveable_tiles =  [] # 
        try:
            layers = self.tmx_mapdata.get_layer_by_name("Enemy_pos") # each map has this layer for collideable tiles
            for x,y,surf in layers.tiles():
                
                unmoveable_tiles.append([x,y])     
            return unmoveable_tiles
        except Exception:
            messagebox.showinfo(title="infosys",message = "Error loading map")
            exit   
        
    def grab_unmoveable_tiles(self,):
        unmoveable_tiles =  [] # 
        try:
            layers = self.tmx_mapdata.get_layer_by_name("STOPGAPS") # each map has this layer for collideable tiles
            for x,y,surf in layers.tiles():
                
                unmoveable_tiles.append([x,y])     
            return unmoveable_tiles
        except Exception:
            messagebox.showinfo(title="infosys",message = "Error loading map")
            exit   
    def grab_hover_tiles(self,):
        
        NXTLVL_tiles =  [] 
        try:
            layers = self.tmx_mapdata.get_layer_by_name("NXTLVL") # each map has this layer for collideable tiles
            for x,y,surf in layers.tiles():
                
                NXTLVL_tiles.append([x,y])     
        
            return NXTLVL_tiles
        except Exception:
            messagebox.showinfo(title="infosys",message = "Error loading map")
            exit   
    def grab_moveable_tiles(self,):

        moveable_tiles = []
        try:
            map_layout = self.grab_map_layout()
            unmoveable_tiles = self.grab_unmoveable_tiles()
            
            for tile in map_layout:
                if tile not in unmoveable_tiles:
                    moveable_tiles.append(tile) # checks tiles against unmoveable tiles, so it only grabs tiles that are moveable
            
            return moveable_tiles
        except Exception:
            messagebox.showinfo(title="infosys",message = "Error loading map")
            exit   
    
    def grab_start_coords(self, enemy_rect): # grabs the enemies coordinates relative to the position of the tiles with the size 32X32
        enemy_tile_x = enemy_rect.x // self.tmx_mapdata.tilewidth 
        enemy_tile_y = enemy_rect.y // self.tmx_mapdata.tileheight
        return ([enemy_tile_x, enemy_tile_y])  # Return the start coordinates

    def grab_end_coords(self, pos):
        pos_x = pos[0] // self.tmx_mapdata.tilewidth  # Calculate tile x-coordinate
        pos_y = pos[1] // self.tmx_mapdata.tileheight  # Calculate tile y-coordinate
        return ([pos_x, pos_y])  # Return the end coordinates
    ##### A* PATHFINDING ALGORITHM #########
    ## REFERENCE -- https://www.youtube.com/watch?v=JtiK0DOeI4A&t=215s
    def Aaron_Star_PathFinding(self, enemy_rect, end_pos):
        #print("ENEMY POS",(enemy_rect.x//32,enemy_rect.y//32))
        self.START_TILE = self.grab_start_coords(enemy_rect)
        #print("start tile loaded", self.START_TILE)
        self.START_TILE = tuple(self.START_TILE)  # Convert START_TILE to a tuple before returning
        #print("START TILE TUPLE", self.START_TILE)
        self.END_TILE = tuple(end_pos)  # Use end_pos to get end coordinates
        #print("end tile loaded", self.END_TILE)
        self.END_TILE = tuple(self.END_TILE)  # Convert END_TILE to a tuple before returning
        #print("END TILE TUPLE", self.END_TILE)

        #print("START TILE", self.START_TILE)
        #print("END TILE", self.END_TILE)
        self.moveable_tiles = self.grab_moveable_tiles()
        #print("MAP LAYOUT", self.moveable_tiles)
        self.unmoveable_tiles = self.grab_unmoveable_tiles()

        open_set = []  # Nodes to be evaluated
        closed_set = set()  # using set() allows for faster searching due, time complexity of O(1)

        # Initialize the start node
        start_node = {
            'position': self.START_TILE,
            'g_cost': 0,
            'h_cost': self.h(self.START_TILE, self.END_TILE),
            'f_cost': 0,
            'last_node': None
        }
        #print("CURRENT START NODE DETAILS",start_node)
        start_node['f_cost'] = start_node["g_cost"] + start_node["h_cost"]
        open_set.append(start_node)
        check_direction = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        while open_set:
            open_set.sort(key=lambda node: node["f_cost"])  # Sort nodes based on f_cost
            current_node = open_set.pop(0)  # Remove the first item and add it to the current_node
            #print("current node", current_node["position"])
            #print("current node f cost", current_node["f_cost"])
            closed_set.add(tuple(current_node["position"]))  # Set as tuple for hash table

            if current_node["position"] == (self.END_TILE):  # If current node is the end tile
                #print("END TILE REACHED")
                path = []
                while current_node:  # Build the path
                    #print("current node to append to path:",current_node["position"])
                    path.append(current_node["position"]) # adds the current nodes position into the list
                    current_node = current_node["last_node"]
                    
                return path  # flips the list so that it can iterated through in main game loop
            # iterates through each offset
            for offset in check_direction:
                neighbour_pos = (current_node["position"][0] + offset[0], current_node["position"][1] + offset[1]) # adds the offset onto the current node 
                #print(neighbour_pos)
                

                # Check if the neighbor position is within bounds
                if  list(neighbour_pos) not in self.moveable_tiles:
                    #print(list(neighbour_pos),"is out of bounds")
                    continue  # Skip out of bounds neighbors
                #print("NEIGHBOUR", neighbour_pos)

                if neighbour_pos in self.unmoveable_tiles or neighbour_pos in closed_set:
                    #print("neighbour")
                    continue  # Skip if it's unmovable or already evaluated
                # Calculate costs
                g_cost = current_node["g_cost"] + 1
                #print("G COST", g_cost)
                h_cost = self.h(neighbour_pos, self.END_TILE)
                #print("H COST", h_cost)
                f_cost = g_cost + h_cost
                #print("F COST", f_cost)

                neighbor_node = {
                    'position': neighbour_pos,
                    'g_cost': g_cost,
                    'h_cost': h_cost,
                    'f_cost': f_cost,
                    'last_node': current_node
                }
                # Check if the neighbor node is already in the open set
                if any(node['position'] == neighbor_node['position'] for node in open_set):
                    continue

                open_set.append(neighbor_node)

        return []  # Return an empty list if no path is found
   
    # calculates manhatten distance
    def h(self,p1,p2):
        x1,y1 = p1
        x2,y2 = p2
        return abs(x1-x2) + abs(y1-y2)


def test_pathfinding():
    # Initialize Pygame
    pygame.init()
    screen = pygame.display.set_mode((800, 600))

    # Load tilemap
    tilemap_file = r'C:\Users\aaron\Documents\NEA\Endless_Mode\Endless_Map_test.tmx'  # Update with tilemap path
    tilemap = load_tilemap(tilemap_file)

    # Define start and end positions (rectangles)
    start_rect = pygame.Rect(100, 100, 32, 32)  # Example start position

    # Run the pathfinding algorithm
    tilemap.grab_start_position()
    print(tilemap.Aaron_Star_PathFinding(start_rect,[12984032943,4768899009098]))
    pygame.quit()
test_pathfinding()