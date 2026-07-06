import os
import pygame

class object:
    position = pygame.Vector2(0, 0)



class collision_shape(object):
    size = pygame.Vector2(1, 1)



class physics_object(object):
    velocity = pygame.Vector2(0, 0)
    is_fixed = False
    mass = 1
    collision = collision_shape()#(1, 1)



class render_object(object):
    draw_surface = None

    def __init__(self):
        self.try_set_draw_surface()

    def try_set_draw_surface(self):
        if pygame.display.get_init():
            self.draw_surface = pygame.display.get_surface()
        else:
            print("Screen is not initialised yet...")

    def render(self):
        self.try_set_draw_surface()
        pygame.draw.rect(self.draw_surface, "#221065", pygame.Rect(self.position.x, self.position.y, 25, 25))



class render_sprite(render_object):
    sprite = None

    def __init__(self, sprite_path):
        super().__init__()
        self.sprite = pygame.image.load(os.path.join('resources\\', sprite_path))
    
    def render(self):
        self.try_set_draw_surface()
        sprite_rect = self.sprite.get_rect()

        sprite_rect.left = self.position.x
        sprite_rect.top = self.position.y

        self.draw_surface.blit(self.sprite, sprite_rect)