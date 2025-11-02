import pygame
import pymunk
import pymunk.pygame_util

pygame.init()

WIDTH=800
HEIGHT=600
FPS=60
PI=3.141592654
clock=pygame.time.Clock()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Angry Birds')

score=0
attempts=5

font=pygame.font.SysFont('Arial', 20)
font2=pygame.font.SysFont('Arial', 100)

bird_image=pygame.image.load('images/bird.png')
bird_image=pygame.transform.scale(bird_image,(50,50))

background_image=pygame.image.load('images/background.jpg')
background_image=pygame.transform.scale(background_image,(WIDTH,HEIGHT))

block_image=pygame.image.load('images/wood1.png')
block_image=pygame.transform.scale(block_image,(60,60))

pig_image=pygame.image.load('images/pig.png')
pig_image=pygame.transform.scale(pig_image,(50,50))

gamewin_sound=pygame.mixer.Sound("Sounds/win.mp3")
gamelose_sound=pygame.mixer.Sound("Sounds/lose.mp3")
hit_sound=pygame.mixer.Sound("Sounds/hit.mp3")
launch_sound=pygame.mixer.Sound("Sounds/launch.mp3")
pygame.mixer.music.load("Sounds/background_music.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

draw_options=pymunk.pygame_util.DrawOptions(screen)
space=pymunk.Space()
space.gravity = (0,981)

def create_bird(x,y):
    bird_body = pymunk.Body(1, pymunk.moment_for_circle(1,0,50))
    bird_body.position = (x,y)
    bird_shape=pymunk.Circle(bird_body, 50)
    bird_shape.elasticity = 0.8
    bird_shape.friction = 0.5
    space.add(bird_body, bird_shape)
    return (bird_body,bird_shape)

bird_body,bird_shape=create_bird(100,HEIGHT-100)

def create_pig(x,y):
    pig_body = pymunk.Body(1, pymunk.moment_for_circle(1,0,25))
    pig_body.position = (x,y)
    pig_shape=pymunk.Circle(pig_body,25)
    pig_shape.elasticity = 0.5
    pig_shape.friction = 0.8
    space.add(pig_body,pig_shape)
    return (pig_body,pig_shape)

pigs=[create_pig(510,450), create_pig(570,450), create_pig(525,390)]

def create_ground():
    ground_body=pymunk.Body(body_type=pymunk.Body.STATIC)
    ground_body.position=(WIDTH/2,HEIGHT-50)
    ground_shape=pymunk.Segment(ground_body,(-WIDTH/2,0),(WIDTH/2,0),10)
    ground_shape.friction=0.95
    ground_shape.body.angle=0
    space.add(ground_body,ground_shape)
    return (ground_body,ground_shape)

ground_body,ground_shape=create_ground()

def create_blocks(x,y):
    block_body=pymunk.Body(1, pymunk.moment_for_box(1,(60,60)))
    block_body.position=(x,y)
    block_shape=pymunk.Poly.create_box(block_body,(60,60))
    block_shape.elasticity=0.4
    block_shape.friction=0.95
    space.add(block_body,block_shape)
    return(block_body,block_shape)

blocks=[create_blocks(600,500),create_blocks(600,430),create_blocks(450,500),create_blocks(450,430),create_blocks(480,360),create_blocks(570,360),create_blocks(525,300)]

def draw_objects():
    bird_pos=bird_body.position
    screen.blit(background_image,(0,0))
    screen.blit(bird_image,(bird_pos.x,bird_pos.y))
    for body,shape in blocks:
        block_pos=body.position
        angle=body.angle*180/PI
        block=pygame.transform.rotate(block_image,angle)
        rect=block.get_rect(center=(block_pos.x,block_pos.y))
        screen.blit(block,rect.topleft)
    for body,shape in pigs:
        pig_pos=body.position
        angle=body.angle*180/PI
        pig=pygame.transform.rotate(pig_image,angle)
        rect=pig.get_rect(center=(pig_pos.x,pig_pos.y))
        screen.blit(pig,rect.topleft)

gamewin_check=False
gamelose_check=False

gameover=font2.render("GAME OVER", True, "red")
gameover_rect=gameover.get_rect(center=(WIDTH/2,HEIGHT/2))

gamewin=font2.render("CONGRATULATIONS", True, "green")
gamewin_rect=gamewin.get_rect(center=(WIDTH/2,HEIGHT/2))

gameloop=True

while gameloop:
    screen.fill("black")
    space.step(1/60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameloop=False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos=pygame.mouse.get_pos()
            bird_body.position=(100,HEIGHT-100)
            bird_body.velocity=((mouse_pos[0]-100)*4,(mouse_pos[1]-(HEIGHT-100))*4)
            launch_sound.play()
            attempts-=1

    for body,shape in pigs:
        if body.position.x>WIDTH:
            space.remove(body,shape)
            pigs.remove((body,shape))
            hit_sound.play()
            score+=1
        else:
            screen.blit(pig_image,(body.position.x,body.position.y))
    #space.debug_draw(draw_options)
    draw_objects()

    scoretext=font.render("Score:"+str(score), True, "white")
    text_surface=scoretext.get_rect()
    text_surface.topleft=(30,30)
    screen.blit(scoretext,text_surface)

    if attempts<0:
        gamelose_check=True
    if attempts==0 and bird_body.position.x>WIDTH:
        gamelose_check=True
    if score==3:
        gamewin_check=True

    if gamewin_check==True:
        screen.blit(gamewin,gamewin_rect)
        gamewin_sound.play()
        pygame.display.update()
        pygame.mixer.music.stop()
        pygame.time.delay(1500) 
        gameloop=False

    if gamelose_check==True:
        screen.blit(gameover,gameover_rect)
        gamelose_sound.play()
        pygame.display.update()
        pygame.mixer.music.stop()
        pygame.time.delay(1500)
        gameloop=False

    attemptstext=font.render("Attempts:"+str(attempts), True, "white")
    text_surface2=attemptstext.get_rect()
    text_surface2.topright=(WIDTH-30,30)
    screen.blit(attemptstext,text_surface2)

    clock.tick(FPS)
    pygame.display.flip()
pygame.quit()