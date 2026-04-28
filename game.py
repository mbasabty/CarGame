import pygame, sys, random

pygame.init()

# ---------------- SCREEN ----------------
width, height = 800, 800
road_width = int(width / 1.6)
roadmark_w = int(width / 80)

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Car Game")

# ---------------- LOAD ASSETS ----------------
car_img = pygame.image.load("images/car1.png")
car2_img = pygame.image.load("images/car2.png")

tree = pygame.image.load("images/tree.png")
tree = pygame.transform.scale(tree, (60, 60))

# ---------------- MUSIC ----------------
pygame.mixer.init()

music_file = "music/Men I Trust - Tailwhip (Instrumental with Lyrics).mp3"
pygame.mixer.music.load(music_file)
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)  # loop forever

music_on = True

# ---------------- COLORS ----------------
YELLOW = (255, 240, 60)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# ---------------- SETUP ----------------
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 60)

high_score = 0


# ---------------- FUNCTIONS ----------------
def draw_trees():
    for y in range(0, height, 80):
        screen.blit(tree, (width/2 - road_width/2 - 80, y))
        screen.blit(tree, (width/2 + road_width/2 + 20, y))


def reset_game():
    car = car_img.get_rect(center=(width/2 - road_width/4, height*0.8))
    car2 = car2_img.get_rect(center=(width/2 + road_width/4, height*0.2))
    return car, car2


def draw_pause_menu():
    overlay = pygame.Surface((width, height))
    overlay.set_alpha(180)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    title = big_font.render("PAUSED", True, WHITE)
    screen.blit(title, title.get_rect(center=(width/2, 200)))

    options = [
        "R - Retry",
        "Q - Quit",
        "M - Music ON/OFF",
        "P - Resume"
    ]

    for i, text in enumerate(options):
        t = font.render(text, True, WHITE)
        screen.blit(t, t.get_rect(center=(width/2, 350 + i * 50)))


def draw_game_over(score, high_score):
    overlay = pygame.Surface((width, height))
    overlay.set_alpha(180)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    t1 = big_font.render("GAME OVER", True, WHITE)
    t2 = font.render(f"Score: {score}", True, WHITE)
    t3 = font.render(f"High Score: {high_score}", True, WHITE)
    t4 = font.render("R = Retry | Q = Quit", True, WHITE)

    screen.blit(t1, t1.get_rect(center=(width/2, height/2 - 80)))
    screen.blit(t2, t2.get_rect(center=(width/2, height/2)))
    screen.blit(t3, t3.get_rect(center=(width/2, height/2 + 40)))
    screen.blit(t4, t4.get_rect(center=(width/2, height/2 + 120)))


# ---------------- MAIN GAME LOOP ----------------
def game_loop():
    global high_score, music_on

    car_location, car2_location = reset_game()

    speed = 9
    score = 0
    paused = False
    game_over = False

    running = True

    while running:

        # -------- EVENTS --------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                # ---------------- PAUSE MENU ----------------
                if not game_over:

                    if event.key == pygame.K_p:
                        paused = not paused

                    if paused:
                        if event.key == pygame.K_r:
                            return "RETRY"

                        if event.key == pygame.K_q:
                            pygame.quit()
                            sys.exit()

                        if event.key == pygame.K_m:
                            music_on = not music_on
                            if music_on:
                                pygame.mixer.music.unpause()
                            else:
                                pygame.mixer.music.pause()

                    # movement only when not paused
                    if not paused:
                        if event.key in [pygame.K_a, pygame.K_LEFT]:
                            car_location = car_location.move([-road_width/2, 0])
                        if event.key in [pygame.K_d, pygame.K_RIGHT]:
                            car_location = car_location.move([road_width/2, 0])

                # ---------------- GAME OVER CONTROLS ----------------
                else:
                    if event.key == pygame.K_r:
                        return "RETRY"
                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()

        # -------- GAME LOGIC --------
        if not paused and not game_over:

            score += 1

            car2_location[1] += speed
            if car2_location[1] > height:
                if random.randint(0, 1) == 0:
                    car2_location.center = (width/2 - road_width/4, -200)
                else:
                    car2_location.center = (width/2 + road_width/4, -200)

            if car2_location.colliderect(car_location):
                game_over = True
                if score > high_score:
                    high_score = score

        # -------- DRAW --------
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
        screen.blit(car_img, car_location)
        screen.blit(car2_img, car2_location)

        # HUD
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
        screen.blit(font.render(f"High Score: {high_score}", True, WHITE), (10, 40))

        # Pause menu
        if paused:
            draw_pause_menu()

        # Game over screen
        if game_over:
            draw_game_over(score, high_score)

        pygame.display.flip()
        clock.tick(60)


# ---------------- MAIN LOOP ----------------
while True:
    result = game_loop()
    if result == "RETRY":
        continue