import pygame
import random

# Screen and game settings
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
FONT_SIZE = 60

# Initialize Pygame
pygame.init()

# TODO 1: Load and scale the background image
background_image = pygame.transform.scale(
    pygame.image.load("pet_bg.jpg"), (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# TODO 2: Create the system font
font = pygame.font.SysFont("Arial", FONT_SIZE)


class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()

    # TODO 3: Move the sprite while keeping it inside the screen
    def move(self, x_change, y_change):
        self.rect.x = max(
            0, min(SCREEN_WIDTH - self.rect.width, self.rect.x + x_change)
        )
        self.rect.y = max(
            0, min(SCREEN_HEIGHT - self.rect.height, self.rect.y + y_change)
        )


# Set up the display window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")

# Create sprite group and sprites
all_sprites = pygame.sprite.Group()

pet = Sprite(pygame.Color("brown"), 40, 40)
pet.rect.x = 30
pet.rect.y = 180
all_sprites.add(pet)

pet_food = Sprite(pygame.Color("orange"), 30, 30)
pet_food.rect.x = random.randint(100, SCREEN_WIDTH - 30)
pet_food.rect.y = random.randint(0, SCREEN_HEIGHT - 30)
all_sprites.add(pet_food)

# Game loop variables
running = True
food_collected = False
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not food_collected:
        # TODO 4: Read arrow keys and move the pet
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED
        pet.move(x_change, y_change)

        # TODO 5: Check for collision with the food
        if pet.rect.colliderect(pet_food.rect):
            all_sprites.remove(pet_food)
            food_collected = True

    # Draw background and sprites
    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)

    # TODO 6: Display centered completion message
    if food_collected:
        message = font.render("Food Collected!", True, pygame.Color("black"))
        text_x = (SCREEN_WIDTH - message.get_width()) // 2
        text_y = (SCREEN_HEIGHT - message.get_height()) // 2
        screen.blit(message, (text_x, text_y))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()