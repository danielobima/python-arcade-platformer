import arcade
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE

class BaseView(arcade.View):
    """Base class for our views to handle common functionality"""
    def __init__(self, state_manager):
        super().__init__()
        self.state_manager = state_manager

class MenuView(BaseView):
    """Main Menu View"""
    def on_show_view(self):
        arcade.set_background_color(arcade.color.DARK_SLATE_BLUE)

    def on_draw(self):
        self.clear()
        arcade.draw_text("Main Menu", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 50,
                         arcade.color.WHITE, font_size=50, anchor_x="center")
        arcade.draw_text("Press ENTER to Start", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2,
                         arcade.color.WHITE, font_size=20, anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            self.state_manager.show_game()

class GameOverView(BaseView):
    """Game Over View"""
    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)

    def on_draw(self):
        self.clear()
        arcade.draw_text("Game Over", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 50,
                         arcade.color.RED, font_size=50, anchor_x="center")
        arcade.draw_text("Press ENTER to Restart", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2,
                         arcade.color.WHITE, font_size=20, anchor_x="center")
        arcade.draw_text("Press ESC to Main Menu", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 - 40,
                         arcade.color.WHITE, font_size=20, anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            self.state_manager.show_game()
        elif key == arcade.key.ESCAPE:
            self.state_manager.show_menu()

class GameWinView(BaseView):
    """Game Won View"""
    def on_show_view(self):
        arcade.set_background_color(arcade.color.DARK_GOLDENROD)

    def on_draw(self):
        self.clear()
        arcade.draw_text("You Win!", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 50,
                         arcade.color.WHITE, font_size=50, anchor_x="center")
        arcade.draw_text("Press ENTER to Restart", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2,
                         arcade.color.WHITE, font_size=20, anchor_x="center")
        arcade.draw_text("Press ESC to Main Menu", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 - 40,
                         arcade.color.WHITE, font_size=20, anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            self.state_manager.show_game()
        elif key == arcade.key.ESCAPE:
            self.state_manager.show_menu()

class LoadingView(BaseView):
    """Loading View"""
    def on_show_view(self):
        arcade.set_background_color(arcade.color.AMAZON)

    def on_draw(self):
        self.clear()
        arcade.draw_text("Loading...", WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2,
                         arcade.color.WHITE, font_size=30, anchor_x="center")
