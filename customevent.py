#Write a Python program to add two sprites and create a custom event of changing the colour of the sprites.
import pygame
import random
class Sprite:
    def __init__(self, x, y, width, height, colour, dx, dy):
        self.rect = pygame.Rect(x, y, width, height)
        self.colour = colour
        self.dx = dx
        self.dy = dy
    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)
    def move(self):
        self.rect.x += self.dx
        self.rect.y += self.dy
    def bounce_if_needed(self, screen_width, screen_height):
        if self.rect.left <= 0 or self.rect.right >= screen_width:
            self.dx = -self.dx
        if self.rect.top <= 0 or self.rect.bottom >= screen_height:
            self.dy = -self.dy
    def change_colour(self):
        self.colour = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
def main():
    pygame.init()
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Custom Event Color Change")
    clock = pygame.time.Clock()
    sprite1 = Sprite(100, 100, 50, 50, (255, 0, 0), 4, 3)
    sprite2 = Sprite(200, 200, 50, 50, (0, 0, 255), -3, 4)
    COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(COLOR_CHANGE_EVENT, 1000)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == COLOR_CHANGE_EVENT:
                sprite1.change_colour()
                sprite2.change_colour()
        sprite1.move()
        sprite2.move()
        sprite1.bounce_if_needed(screen_width, screen_height)
        sprite2.bounce_if_needed(screen_width, screen_height)
        screen.fill((0, 0, 0))
        sprite1.draw(screen)
        sprite2.draw(screen)
        pygame.display.update()
        clock.tick(60)
    pygame.quit()
if __name__ == "__main__":
    main()
