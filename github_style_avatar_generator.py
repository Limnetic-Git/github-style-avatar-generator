import pygame, random

def gen_picture(seed):
    global random_color
    random.seed(seed)
    random_color = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]
    picture = [[0, 0, 0, 0, 0] for _ in range(5)]
    for x in range(3):
        for y in range(5):
            r = random.randint(0, 1)
            picture[x][y] = r
            picture[4-x][y] = r
    return picture

pygame.init()

FPS = 100

WIN_WIDTH, WIN_HEIGHT = 5*32 + 32, 5*32 + 32
sc = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
clock = pygame.time.Clock()

picture_seed = random.randint(0, 40000)
print(f'PICTURE SEED: {picture_seed}')

random_color = 'black'


picture = gen_picture(picture_seed)

while True:
    sc.fill('white')
    
    for x in range(len(picture)):
        for y in range(len(picture)):
            if picture[x][y]:
                pygame.draw.rect(sc, random_color, (x * 32 + 16, y * 32 + 16, 32, 32))
    
    clock.tick(FPS)
    
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            exit()
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_SPACE:
                picture_seed = random.randint(0, 40000)
                picture = gen_picture(picture_seed)
                print(f'PICTURE SEED: {picture_seed}')
                

                
    pygame.display.update()