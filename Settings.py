
import pygame

# Screen Dimensions
#ScreenWidth = 1280  
#ScreenHeight = 736
ScreenWidth = 1280
ScreenHeight = 720

print(f"ScreenWidth: {ScreenWidth}, ScreenHeight: {ScreenHeight}")
clock = pygame.time.Clock()

##player settings
Player_org_X = 400
Player_org_Y = 100

player_speed = 0.5
Bullet_TTL = 750


## Level 1 SEt up
Tile_Size = 64
Grid_Width = 1280 // Tile_Size
Grid_Height = 720 // Tile_Size

# Camera Set up

