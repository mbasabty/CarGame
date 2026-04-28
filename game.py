import pygame, sys, random

pygame.init()

# Screen setup
width, height = 800, 800
road_width = int(width / 1.6)
roadmark_w = int(width / 80)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Car Game")

# Load cars
car = pygame.image.load("images/car1.png")
car_location = car.get_rect(center=(width/2 - road_width/4, height*0.8))

car2 = pygame.image.load("images/car2.png")
car2_location = car2.get_rect(center=(width/2 + road_width/4, height*0.2))

# Load tree image
tree = pygame.image.load("images/tree.png")
tree = pygame.transform.scale(tree, (60, 60))

# Colors
YELLOW = (255, 240, 60)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)

# Speed
speed = 9
clock = pygame.time.Clock()

paused = False  # <-- PAUSE STATE


def draw_trees():
    for y in range(0, height, 80):
        screen.blit(tree, (width/2 - road_width/2 - 80, y))
        screen.blit(tree, (width/2 + road_width/2 + 20, y))


running = True
while running:
    # --- Event handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # PAUSE TOGGLE
            if event.key == pygame.K_p:
                paused = not paused

            # Only allow movement if NOT paused
            if not paused:
                if event.key in [pygame.K_a, pygame.K_LEFT]:
                    car_location = car_location.move([-road_width/2, 0])
                if event.key in [pygame.K_d, pygame.K_RIGHT]:
                    car_location = car_location.move([road_width/2, 0])

    # --- GAME LOGIC (only runs if not paused) ---
    if not paused:

        # Move enemy car
        car2_location[1] += speed
        if car2_location[1] > height:
            if random.randint(0, 1) == 0:
                car2_location.center = (width/2 - road_width/4, -200)
            else:
                car2_location.center = (width/2 + road_width/4, -200)

        # Collision check
        if car2_location.colliderect(car_location):
            font = pygame.font.SysFont("Arial", 60)
            text = font.render("GAME OVER", True, (255, 0, 0))
            screen.blit(text, text.get_rect(center=(width/2, height/2)))
            pygame.display.update()
            pygame.time.wait(2000)
            running = False

    # --- Drawing ---
    screen.fill(GREEN)

    draw_trees()

    # Road
    pygame.draw.rect(screen, (50, 50, 50),
                     (width/2-road_width/2, 0, road_width, height))

    pygame.draw.rect(screen, YELLOW,
                     (width/2-roadmark_w/2, 0, roadmark_w, height))

    pygame.draw.rect(screen, WHITE,
                     (width/2-road_width/2+roadmark_w*2, 0, roadmark_w, height))

    pygame.draw.rect(screen, WHITE,
                     (width/2+road_width/2-roadmark_w*3, 0, roadmark_w, height))

    # Cars
    screen.blit(car, car_location)
    screen.blit(car2, car2_location)

    # PAUSE TEXT
    if paused:
        font = pygame.font.SysFont("Arial", 70)
        text = font.render("PAUSED", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(width/2, height/2)))

    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()