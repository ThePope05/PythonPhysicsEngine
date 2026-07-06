import game_constants
import typing
import classes.game_engine as game_engine
import classes.player as player

def calculate_gravity(object_mass):
    return object_mass * game_constants.gravity

def do_physics():
    for object in game_constants.physics_objects:
        object = typing.cast(game_engine.physics_object, object) # does nothing except typing for the ide

        if object.is_fixed:
            continue

        object.velocity.y += calculate_gravity(object.mass * game_constants.physics_step_scale)

        on_edge_bounce(object)

        object.position.x += object.velocity.x
        object.position.y += object.velocity.y

        #TODO: Move to somewhere else
        if (isinstance(object, player.player)):
            object = typing.cast(player.player, object) # does nothing except typing for the ide
            object.sprite.position = object.position


def on_edge_bounce(object):
    pixels_over_edge = (object.position.y + object.collision.size.y) - game_constants.windows_size[1]
    
    if pixels_over_edge > -.1:
        object.position.y -= pixels_over_edge
        object.velocity.y = 0