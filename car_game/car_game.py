import pygame
from random import choice

pygame.init()

# Screen size
WIDTH = 1512
HEIGHT = 850

# NPC car frames (cropped from sprite sheet)
NPC_CAR_FRAMES = [
    (268, 20, 248, 360),
    (268 + 248, 20, 248, 360),
    (20, 360 + 20, 248, 360),
    (20 + 248, 360 + 20, 248, 360),
    (268 + 248, 360 + 20, 248, 360)
]
# Initialize variables
npc_cars = []
score = 0
LANES = [300, HEIGHT // 3, HEIGHT - 300]
MAX_CARS = 5  # Limit number of NPC cars

# Initialize screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Game")

# Load images
ALL_CARS = pygame.image.load("car_game/cars.png").convert_alpha()
road = pygame.image.load("car_game/road.png")
road = pygame.transform.scale(road, (WIDTH, HEIGHT))

# Define game events
NEW_CAR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(NEW_CAR_EVENT, 1500)  # Generate a new car every 1.5 secs

SCORE_EVENT = pygame.USEREVENT + 2
pygame.time.set_timer(SCORE_EVENT, 1000)  # Update score every 1 sec

class UserCar:
    def __init__(self):
        self.image = ALL_CARS.subsurface((20, 20, 288, 401))
        self.image = pygame.transform.scale(self.image, (260, 340))
        self.image = pygame.transform.rotate(self.image, -90)
        self.x = 50
        self.y = HEIGHT // 3  # Start in the middle lane
        self.speed = 5

    def move(self, keys):
        if keys[pygame.K_UP] and self.y > 0:
            self.y -= self.speed
        if keys[pygame.K_DOWN] and self.y < HEIGHT - 300:
            self.y += self.speed

    def draw(self):
        screen.blit(self.image, (self.x, self.y))

class NpcCar:
    def __init__(self):
        global LANES
        self.image = ALL_CARS.subsurface(choice(NPC_CAR_FRAMES))
        self.x = WIDTH - 310
        if len(LANES) > 0:
            self.y = choice(LANES)
            LANES.remove(self.y)
        else:
            LANES = [300, HEIGHT // 3, HEIGHT - 300]
            self.y = choice(LANES)
            LANES.remove(self.y)
        self.speed = 5
        npc_cars.append(self)
        self.draw()

    def draw(self):
        screen.blit(self.image, (self.x, self.y))
    
    def move(self, mainCar):
        self.x -= self.speed
        if self.x < -300:
            npc_cars.remove(self)
            npc_cars.append(NpcCar())
        self.check_collision(mainCar)

    def check_collision(self, mainCar):
        global running
        self_rect = pygame.Rect(self.x, self.y, 180, 250)
        main_car_rect = pygame.Rect(mainCar.x, mainCar.y, 180, 250)

        if self_rect.colliderect(main_car_rect):
            print("💥 Collision!")
            running = False


running = True
main_car = UserCar()

while running:
    screen.blit(road, (0, 0))  # Draw background

    keys = pygame.key.get_pressed()
    main_car.move(keys)
    main_car.draw()

    if len(npc_cars) > 0:
        for car in npc_cars:
            car.move(main_car)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == SCORE_EVENT:
            score += 1
            print(f"🏆 Score: {score}")
        
        if event.type == NEW_CAR_EVENT:
            if len(npc_cars) < MAX_CARS:
                npc_cars.append(NpcCar())


pygame.quit()