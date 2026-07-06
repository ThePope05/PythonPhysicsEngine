import pygame
import classes.game_engine as game_engine

class player(game_engine.physics_object):
    sprite = game_engine.render_sprite("Player.png")

    def __init__(self):
        self.collision.size = pygame.Vector2(32, 56)
        self.mass = 32 * 56