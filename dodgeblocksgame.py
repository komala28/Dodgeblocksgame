import pygame
import random
import sys
pygame.init()
WIDTH,HEIGHT=400,500
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Dodge the Blocks")
#colors
black=(0,0,0)
white=(255,255,255)
red=(255,0,0)
green=(0,255,0)
#clock
clock=pygame.time.Clock()
#player
player_width=50
player_height=50
player_x=WIDTH//2-player_width//2
player_y=HEIGHT-player_height-10
player_speed=7
#blocks
block_width=50
block_height=50
block_x=random.randint(0,WIDTH-block_width)
block_y=-block_height
block_speed=6
#score
score=0
font=pygame.font.SysFont(None,36)
def draw_score(score):
    text=font.render(f"Score: {score}",True,white)
    screen.blit(text,(10,10))
def game_over():
    text=font.render("game over",True,red)
    txt=font.render(f"score:{score}",True,white)
    screen.blit(text,(120,220))
    screen.blit(txt,(130,250))
    pygame.display.update()
    pygame.time.delay(2000)
    pygame.quit()
    sys.exit()
#game loop
running=True
while running:
    screen.fill(black)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    #player movement
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x>0:
        player_x-=player_speed
    if keys[pygame.K_RIGHT] and player_x<WIDTH-player_width:
        player_x+=player_speed
    #block movement
    block_y+=block_speed
    if block_y>HEIGHT:
        block_y=-block_height
        block_x=random.randint(0,WIDTH-block_width)
        score+=1
        block_speed+=0.2 #increses difficulty
    #collision detection
    player_rect=pygame.Rect(player_x,player_y,player_width,player_height)
    block_rect=pygame.Rect(block_x,block_y,block_width,block_height)
    if player_rect.colliderect(block_rect):
        game_over()
    #draw objects
    pygame.draw.rect(screen,green,player_rect)
    pygame.draw.rect(screen,red,block_rect)
    draw_score(score)
    pygame.display.update()
    clock.tick(60)
pygame.quit()