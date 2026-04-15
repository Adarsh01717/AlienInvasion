import pygame


class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship."""
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = self.screen.get_rect()

        # Load image
        self.image = pygame.image.load('ship_image.bmp')

        # Resize image (optional)
        self.image = pygame.transform.scale(self.image, (120, 120))

        self.rect = self.image.get_rect()

        # Start at bottom center
        self.rect.midbottom = self.screen_rect.midbottom

        # Store float position
        self.x = float(self.rect.x)

        # Movement flags
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Update ship position."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    def blitme(self):
        """Draw the ship."""
        self.screen.blit(self.image, self.rect)   