import pygame

class Ship():
    def __init__(self, screen):
        """Initialize the ship and set its starting position"""
        self.screen = screen

        #Load the ship image and get its rect
        self.image = pygame.image.load('ship_image.bmp')
        # Resize the image (adjust values as needed)
        self.image = pygame.transform.scale(self.image, (150, 150))
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Start each new ship ata the bottom of the screen
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

    def blitme(self):
        """Draw the ship ata its current location"""
        self.screen.blit(self.image, self.rect)      