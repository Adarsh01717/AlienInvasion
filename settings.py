class Settings:
    """Store all game settings."""

    def __init__(self):
        # Screen
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (30, 30, 30)   # Dark theme 🔥

        # Ship
        self.ship_speed = 2.5