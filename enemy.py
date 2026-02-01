import arcade
from constants import *
from player import load_texture_pair

class Enemy(arcade.Sprite):
    def __init__(self, x, y):
        super().__init__(scale=TILE_SCALING)
        self.center_x = x
        self.center_y = y
        
        # Default to facing right
        self.character_face_direction = "right"
        self.cur_texture = 0
        
        # Load Textures
        main_path = ":resources:images/alien/alienBlue"
        self.walk_textures = []
        for i in range(1, 3):
            self.walk_textures.append(load_texture_pair(f"{main_path}_walk{i}.png"))
            
        self.texture = self.walk_textures[0][0]
        self.change_x = ENEMY_SPEED

    def update(self, delta_time: float = 1/60):
        # Update animation only. Movement handled in GameView.
        pass
        
        # Simple animation
        self.cur_texture += 1
        if self.cur_texture >= len(self.walk_textures) * 10:
            self.cur_texture = 0
            
        frame = self.cur_texture // 10
        direction = 1 if self.change_x < 0 else 0
        self.texture = self.walk_textures[frame][direction]

    def reverse(self):
        self.change_x *= -1
