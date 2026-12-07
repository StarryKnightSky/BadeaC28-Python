"""
Pygame base template for opening a window
Sample Python/Pygame Programs
Simpson College Computer Science
http://programarcadegames.com/
http://simpson.edu/computer-science/
Explanation video: http://youtu.be/vRB_983kUMc
"""
import pygame
import math
import random
# Raindrop Record
class Drop:
    def __init__(self,x,y,colour,size):
        self.x = x
        self.y = y
        self.colour = colour
        self.size = size
        self.velocity = 1
    #end procedure
    def move(self):
        if self.y > 500:
            self.x = random.randint(1,699)
            self.y = 0
        else:
            self.y = self.y + self.velocity
    #end procedure
    def draw(self):
        pygame.draw.rect(screen, self.colour, [self.x, self.y, self.size, self.size], 0)
#end record

# Define some colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
DARKBLUE=(0,0,200)
DARKERBLUE=(0,0,150)
EVENDARKERBLUE=(0,0,100)
EVENDARKERTHANDARKERBLUE=(0,0,50)
YELLOW =(255,255,0)
LIGHT_YELLOW = (255,255,123)
DARK_YELLOW = (126, 126,0)
BLUE_YELLOW = (80, 80, 140)
LIGHT_BLUE = (150,150,255)

pygame.init()
# Set the width and height of the screen [width, height]
size = (700, 500)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("My Game")
# Loop until the user clicks the close button.
game_over = False
# Used to manage how fast the screen updates
clock = pygame.time.Clock()
# Initialise Variables
frame = 800
frames = 1200
cx, cy = 320, 500   # Centre
a, b = 600, 490     # Semi-major and semi-minor axes
drops = [Drop(random.randint(1,699),random.randint(1,499),random.choice([LIGHT_BLUE,]),random.randint(2,6)) for row in range(1000)]
# -------- Main Program Loop -----------
while not game_over:
    # --- Main event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
    # --- Game logic should go here
    theta = 2 * math.pi * frame / frames
    x = round(cx + a * math.cos(theta))
    y = round(cy + b * math.sin(theta))
    frame = (frame + 1) % frames

    for drop in drops:
        drop.move()
    #next row

    # --- Screen-clearing code goes here
    # Here, we clear the screen to white. Don't put other drawing commands
    # above this, or they will be erased with this command.
    # If you want a background image, replace this clear with blit'ing the
    # background image.
    screen.fill(WHITE)
    # --- Drawing code should go here
    # Garden
    pygame.draw.rect(screen, GREEN, [0, 300, 700, 200], 0)
    # Sky
    if y < 250:
        pygame.draw.rect(screen, BLUE, [0, 0, 700, 400], 0)
        pygame.draw.rect(screen, BLUE, [2, 2, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [100, 150, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [200, 40, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [300, 120, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [500, 260, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [245, 192, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [382, 220, 4, 4], 0)
        pygame.draw.rect(screen, BLUE, [400, 70, 4, 4], 0)
    elif y <300:
        pygame.draw.rect(screen, DARKBLUE, [0, 0, 700, 400], 0)
    elif y < 350:
        pygame.draw.rect(screen, DARKERBLUE, [0, 0, 700, 400], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [2, 2, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [100, 12, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [200, 150, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [300, 120, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [500, 260, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [245, 192, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [382, 220, 4, 4], 0)
        pygame.draw.rect(screen, BLUE_YELLOW, [400, 70, 4, 4], 0)
    elif y < 400:
        pygame.draw.rect(screen, EVENDARKERBLUE, [0, 0, 700, 400], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [2, 2, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [100, 12, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [200, 40, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [300, 120, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [500, 260, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [245, 192, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [382, 220, 4, 4], 0)
        pygame.draw.rect(screen, DARK_YELLOW, [400, 70, 4, 4], 0)
    else:
        pygame.draw.rect(screen, EVENDARKERTHANDARKERBLUE, [0, 0, 700, 400], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [2, 2, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [100, 12, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [200, 40, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [300, 120, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [500, 260, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [245, 192, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [382, 220, 4, 4], 0)
        pygame.draw.rect(screen, LIGHT_YELLOW, [400, 70, 4, 4], 0)
    
    # House
    pygame.draw.rect(screen, RED, [300, 300, 100, 100], 0)
    # Sun
    pygame.draw.ellipse(screen, YELLOW, [x, y, 60, 60], 0)
    # Rain
    for drop in drops:
        drop.draw()

    # --- Go ahead and update the screen with what we've drawn.
    pygame.display.flip()
    # --- Limit to 60 frames per second
    clock.tick(60)
# Close the window and quit.
pygame.quit()
