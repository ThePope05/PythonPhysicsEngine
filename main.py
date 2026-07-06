import pygame
import game_constants
import classes.player
import physics_utilities

# pygame setup
pygame.init()
screen = pygame.display.set_mode(game_constants.windows_size, pygame.SCALED)
#pygame.display.toggle_fullscreen()
clock = pygame.time.Clock()
running = True

player_body = classes.player.player()
game_constants.physics_objects.append(player_body)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    physics_utilities.do_physics()

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("#651010")
    player_body.sprite.render()

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()