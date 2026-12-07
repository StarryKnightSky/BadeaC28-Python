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

#raindrop record
class Drop:
    def __init__(self):
        self.x=0
        self.y=0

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

pygame.init()

# Set the width and height of the screen [width, height]
size = (700, 500)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("My Game")

# Loop until the user clicks the close button.
done = False

# Used to manage how fast the screen updates
clock = pygame.time.Clock()
xpos = 0
direction = 1
 # initial values - replace ? with your own numbers
frame = 300
frames = 300
cx, cy = 300, 500  # Centre
a, b = 500, 400     # Semi-major and semi-minor axes
#rows, cols(100, 2)
#drpos = [[0 for col in range(cols)] for row in range(rows)]

# -------- Main Program Loop -----------
while not done:
    # --- Main event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    # --- Game logic should go here

    #Code needs to be in a loop   
    theta = 2 * math.pi * frame / frames
    x = round(cx + a * math.cos(theta))
    y = round(cy + b * math.sin(theta))
    frame = (frame + 1) % frames
    
    #for row in drops:
        #if row[1] > 500:
            #row [1] = 0
            #row[0] = random.randint(1,699)
        #else:
            #row[1] = row[1] + 1
        #endif
    #next row
    
    xpos = xpos + direction
    if xpos > 685 or xpos < 0:
        direction = direction * -1
    # --- Screen-clearing code goes here

    # Here, we clear the screen to white. Don't put other drawing commands
    # above this, or they will be erased with this command.

    # If you want a background image, replace this clear with blit'ing the
    # background image.
    screen.fill(WHITE)

    # --- Drawing code should go here
    pygame.draw.rect(screen, GREEN, [-1, 400, 1000, 300], 100)
    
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
    
    

    pygame.draw.ellipse(screen, YELLOW, [x, y, 60, 60], 0)
    pygame.draw.rect(screen, RED, [300, 320, 100, 100], 0)
    # --- Go ahead and update the screen with what we've drawn.
    pygame.display.flip()

    # --- Limit to 60 frames per second
    clock.tick(60)

# Close the window and quit.
pygame.quit()