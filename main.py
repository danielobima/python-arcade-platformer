import arcade
from game_view import GameView
from views import MenuView, GameOverView, LoadingView, GameWinView
from state_manager import StateManager
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE

def main():
    """Main function"""
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    state_manager = StateManager(window)

    menu_view = MenuView(state_manager)
    game_view = GameView(state_manager)
    game_over_view = GameOverView(state_manager)
    game_win_view = GameWinView(state_manager)
    loading_view = LoadingView(state_manager)

    state_manager.set_views(menu_view, game_view, game_over_view, game_win_view, loading_view)
    
    state_manager.show_menu()
    arcade.run()


if __name__ == "__main__":
    main()