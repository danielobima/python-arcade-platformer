import arcade

class StateManager:
    """
    Manages the transitions between different game states (views).
    """
    def __init__(self, window):
        self.window = window
        self.game_view = None
        self.menu_view = None
        self.game_over_view = None
        self.game_win_view = None
        self.loading_view = None

        # Deferred imports to avoid circular dependencies if any, 
        # though we will pass the manager to views so we need to be careful.
        # Ideally, main.py constructs everything. 
        # But for simplicity, we can initialize views here if we import them.
        
    def set_views(self, menu_view, game_view, game_over_view, game_win_view, loading_view):
        """Set the view instances."""
        self.menu_view = menu_view
        self.game_view = game_view
        self.game_over_view = game_over_view
        self.game_win_view = game_win_view
        self.loading_view = loading_view

    def show_menu(self):
        if self.menu_view:
            self.window.show_view(self.menu_view)

    def show_game(self):
        if self.game_view:
            self.game_view.setup() # Reset game when showing it
            self.window.show_view(self.game_view)

    def show_game_over(self):
        if self.game_over_view:
            self.window.show_view(self.game_over_view)

    def show_game_win(self):
        if self.game_win_view:
            self.window.show_view(self.game_win_view)

    def show_loading(self):
        if self.loading_view:
            self.window.show_view(self.loading_view)
