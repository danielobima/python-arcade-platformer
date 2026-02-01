import arcade
from constants import *
from player import PlayerCharacter
from enemy import Enemy

class GameView(arcade.View):
    """
    Main application class.
    """

    def __init__(self, state_manager):
        super().__init__()
        self.state_manager = state_manager

        # Separate variable that holds the player sprite
        self.player_sprite = None

        # Variable to hold our Tiled Map
        self.tile_map = None

        # Replacing all of our SpriteLists with a Scene variable
        self.scene = None

        self.enemy_list = None
        self.player_health = 0

        # A variable to store our camera object
        self.camera = None

        # A variable to store our gui camera object
        self.gui_camera = None

        # This variable will store our score as an integer.
        self.score = 0

        # This variable will store the text for score that we will draw to the screen.
        self.score_text = None

        # Where is the right edge of the map?
        self.end_of_map = 0

        # Level number to load
        self.level = 1

        # Should we reset the score?
        self.reset_score = True

        # Load sounds
        self.collect_coin_sound = arcade.load_sound(":resources:sounds/coin1.wav")
        self.jump_sound = arcade.load_sound(":resources:sounds/jump1.wav")
        self.gameover_sound = arcade.load_sound(":resources:sounds/gameover1.wav")

    def setup(self):
        """Set up the game here. Call this function to restart the game."""
        layer_options = {
            "Platforms": {
                "use_spatial_hash": True
            }
        }
        
        self.player_health = PLAYER_HEALTH
        self.enemy_list = arcade.SpriteList()

        # Load our TileMap
        try:
            self.tile_map = arcade.load_tilemap(
                f"maps/map2_level_{self.level}.json",
                scaling=TILE_SCALING,
                layer_options=layer_options,
            )
        except FileNotFoundError:
            self.state_manager.show_game_win()
            self.level = 1
            return

        # Create our Scene Based on the TileMap
        self.scene = arcade.Scene.from_tilemap(self.tile_map)

        self.scene.add_sprite_list_after("Player", "Foreground")

        self.player_sprite = PlayerCharacter()
        self.player_sprite.center_x = 128
        self.player_sprite.center_y = 128
        self.scene.add_sprite("Player", self.player_sprite)

        # Create a Platformer Physics Engine, this will handle moving our
        # player as well as collisions between the player sprite and
        # whatever SpriteList we specify for the walls.
        # It is important to supply static to the walls parameter. There is a
        # platforms parameter that is intended for moving platforms.
        # If a platform is supposed to move, and is added to the walls list,
        # it will not be moved.
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player_sprite, walls=self.scene["Platforms"], gravity_constant=GRAVITY
        )

        # Initialize our camera, setting a viewport the size of our window.
        self.camera = arcade.Camera2D()

        # Initialize our gui camera, initial settings are the same as our world camera.
        self.gui_camera = arcade.Camera2D()

        # Reset the score if we should
        if self.reset_score:
            self.score = 0
        self.reset_score = True

        # Initialize our arcade.Text object for score
        self.score_text = arcade.Text(f"Score: {self.score}", x=0, y=5)

        self.background_color = arcade.csscolor.CORNFLOWER_BLUE

        # Calculate the right edge of the map in pixels
        self.end_of_map = (self.tile_map.width * self.tile_map.tile_width)
        self.end_of_map *= self.tile_map.scaling
        
        # Spawn some enemies (HARDCODED for now)
        # Raise Y to ensure they spawn above ground
        enemy = Enemy(500, 300)
        self.enemy_list.append(enemy)
        self.scene.add_sprite("Enemies", enemy)
        
        enemy = Enemy(800, 300)
        self.enemy_list.append(enemy)
        self.scene.add_sprite("Enemies", enemy)
        
        print(self.end_of_map)

    def on_draw(self):
        """Render the screen."""

        # Clear the screen to the background color
        self.clear()

        # Activate our camera before drawing
        self.camera.use()

        # Draw our Scene
        self.scene.draw()

        # Activate our GUI camera
        self.gui_camera.use()

        # Draw our Score
        self.score_text.draw()
        
        # Draw Health Bar
        # Background
        arcade.draw_lbwh_rectangle_filled(
            WINDOW_WIDTH - 200, WINDOW_HEIGHT - 40,
            200, 20, arcade.color.RED
        )
        # Current Health
        health_width = 200 * (self.player_health / PLAYER_HEALTH)
        arcade.draw_lbwh_rectangle_filled(
            WINDOW_WIDTH - 200, WINDOW_HEIGHT - 40,
            health_width, 20, arcade.color.GREEN
        )

    def on_update(self, delta_time):
        """Movement and Game Logic"""

        # Move the player using our physics engine
        self.physics_engine.update()
        
        # Update enemies (animation only)
        self.enemy_list.update()
        
        # Enemy Physics and Logic
        for enemy in self.enemy_list:
            
            # --- Gravity and Vertical Movement ---
            enemy.change_y -= GRAVITY
            enemy.center_y += enemy.change_y
            
            # Vertical Collision
            hit_list_y = arcade.check_for_collision_with_list(enemy, self.scene["Platforms"])
            for platform in hit_list_y:
                if enemy.change_y < 0: # Falling
                    enemy.bottom = platform.top
                    enemy.change_y = 0
            
            # --- Horizontal Movement ---
            enemy.center_x += enemy.change_x
            
            # Horizontal Collision (Walls)
            if arcade.check_for_collision_with_list(enemy, self.scene["Platforms"]):
                enemy.center_x -= enemy.change_x # Back out
                enemy.reverse()
                
            # Map Edges
            if enemy.center_x < 0 or enemy.center_x > self.end_of_map:
                enemy.reverse()
                
            # --- Kill Plane ---
            if enemy.top < 0:
                enemy.remove_from_sprite_lists()

        # Update animations
        self.scene.update_animation(
            delta_time,
            ["Coins", "Background", "Player"]
        )
        
        # Check if player fell off the map
        if self.player_sprite.center_y < -100:
            arcade.play_sound(self.gameover_sound)
            self.state_manager.show_game_over()
            return
        
        # Enemy Logic Interactions
        for enemy in self.enemy_list:
            if arcade.check_for_collision(self.player_sprite, enemy):
                # Check if jumping on top
                if self.player_sprite.bottom > enemy.top:
                    enemy.remove_from_sprite_lists()
                    self.score += 100
                    # Bounce player logic?
                    self.player_sprite.change_y = 10
                else:
                    self.player_health -= 1
                    if self.player_health <= 0:
                        arcade.play_sound(self.gameover_sound)
                        self.state_manager.show_game_over()
                        # Move player away to prevent insta-death loop if we didn't switch views
                        self.player_sprite.center_x -= 50

        # See if we hit any coins
        coin_hit_list = arcade.check_for_collision_with_list(
            self.player_sprite, self.scene["Coins"]
        )

        # Loop through each coin we hit (if any) and remove it
        for coin in coin_hit_list:
            # Remove the coin
            coin.remove_from_sprite_lists()
            arcade.play_sound(self.collect_coin_sound)
            self.score += 75
            self.score_text.text = f"Score: {self.score}"

        if arcade.check_for_collision_with_list(
            self.player_sprite, self.scene["Don't Touch"]
        ):
            arcade.play_sound(self.gameover_sound)
            self.state_manager.show_game_over()

        # Check if the player got to the end of the level
        if self.player_sprite.center_x >= self.end_of_map:
            # Advance to the next level
            self.level += 1

            # Turn off score reset when advancing level
            self.reset_score = False

            # Reload game with new level
            self.setup()

        # Center our camera on the player
        self.camera.position = self.player_sprite.position

    def on_key_press(self, key, modifiers):
        """Called whenever a key is pressed."""

        if key == arcade.key.ESCAPE:
            self.state_manager.show_menu()

        if key == arcade.key.UP or key == arcade.key.W:
            if self.physics_engine.can_jump():
                self.player_sprite.change_y = PLAYER_JUMP_SPEED
                arcade.play_sound(self.jump_sound)

        if key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = -PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = PLAYER_MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        """Called whenever a key is released."""

        if key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = 0
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = 0
