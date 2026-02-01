import arcade
from constants import *

def load_texture_pair(filename):
    """
    Load a texture pair, with the second being a mirror image.
    """
    return [
        arcade.load_texture(filename),
        arcade.load_texture(filename).flip_left_right()
    ]

class PlayerCharacter(arcade.Sprite):
    """Player Sprite with animation"""
    def __init__(self):
        super().__init__()

        # Default to facing right
        self.character_face_direction = "right"

        # Used for flipping between image sequences
        self.cur_texture = 0
        self.scale = 1

        # Track our state
        self.jumping = False
        self.climbing = False
        self.is_on_ladder = False

        # --- Load Textures ---
        main_path = ":resources:images/animated_characters/female_adventurer/femaleAdventurer"

        # Load textures for idle standing
        self.idle_texture_pair = load_texture_pair(f"{main_path}_idle.png")

        # Load textures for walking
        self.walk_textures = []
        for i in range(8):
            texture = load_texture_pair(f"{main_path}_walk{i}.png")
            self.walk_textures.append(texture)

        # Load textures for jumping
        self.jump_texture_pair = load_texture_pair(f"{main_path}_jump.png")

        # Load textures for falling
        self.fall_texture_pair = load_texture_pair(f"{main_path}_fall.png")

        # Set the initial texture
        self.texture = self.idle_texture_pair[0]



    def update_animation(self, delta_time: float = 1/60):

        # Figure out if we need to flip face left or right
        if self.change_x < 0 and self.character_face_direction == "right":
            self.character_face_direction = "left"
        elif self.change_x > 0 and self.character_face_direction == "left":
            self.character_face_direction = "right"

        # Jumping animation
        if self.change_y > 0 and not self.is_on_ladder:
            self.texture = self.jump_texture_pair[1] if self.character_face_direction == "left" else self.jump_texture_pair[0]
            return

        # Falling animation
        if self.change_y < -0.4 and not self.is_on_ladder: # Small threshold to avoid flickering
            self.texture = self.fall_texture_pair[1] if self.character_face_direction == "left" else self.fall_texture_pair[0]
            return

        # Idle animation
        if self.change_x == 0:
            self.texture = self.idle_texture_pair[1] if self.character_face_direction == "left" else self.idle_texture_pair[0]
            return

        # Walking animation
        self.cur_texture += 1
        if self.cur_texture > 7 * 5: # Slower animation (5 frames per texture)
            self.cur_texture = 0
        
        frame = self.cur_texture // 5
        direction = 1 if self.character_face_direction == "left" else 0
        self.texture = self.walk_textures[frame][direction]
