import pygame
import random


pygame.init()

x= 1280
y= 720

screen = pygame.display.set_mode((x,y))
pygame.display.set_caption('caipihead')

fundo = pygame.image.load('imagens/fundo3.jpg').convert_alpha()
fundo = pygame.transform.scale(fundo,(x,y))

person = pygame.image.load('imagens/espacial.png').convert_alpha()
person = pygame.transform.scale(person, (80,80))
person = pygame.transform.rotate(person, -90)

nave= pygame.image.load('imagens/nave.png').convert_alpha()
nave= pygame.transform.scale(nave, (70,70))

missil = pygame.image.load('imagens/principal.png').convert_alpha()
missil = pygame.transform.scale(missil, (30,30))
missil = pygame.transform.rotate(missil, -45)

pos_person_x= 200
pos_person_y= 300

pos_nave_x= 500
pos_nave_y= 360

vel_missil_x = 0
pos_missil_x = 250
pos_missil_y = 300

pontos = 3

triggered = False

rodando = True

font = pygame.font.SysFont('font/font.ttf', 50)

person_rect = person.get_rect()
nave_rect = nave.get_rect()
missil_rect = missil.get_rect()


def respawn():
    x= 1350
    y= random.randint(1,640)
    return[x,y]


def respawn_missil():
    triggered = False
    respawn_missil_x = pos_person_x
    respawn_missil_y = pos_person_y
    vel_x_missil = 0
    return [respawn_missil_x, respawn_missil_y, triggered, vel_x_missil]

def colisions():
    global pontos
    if person_rect.colliderect(nave_rect) or nave_rect.x == 60:
        pontos -=1
        return True
    elif missil_rect.colliderect(nave_rect):
        pontos +=1
        return True
    else:
        return False



while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    screen.blit(fundo,(0,0))

    rel_x = x % fundo.get_rect().width
    screen.blit(fundo, (rel_x - fundo.get_rect().width,0))
    if rel_x < 1280:
        screen.blit(fundo, (rel_x,0))
    

    #teclas
    tecla = pygame.key.get_pressed()
    if tecla[pygame.K_UP] and pos_person_y > 1:
        pos_person_y -=1

        if not triggered:
           pos_missil_y -=1
    
    if tecla[pygame.K_DOWN] and pos_person_y < 665:
        pos_person_y +=1

        if not triggered: 

          pos_missil_y +=1
    
    if tecla[pygame.K_SPACE]:
        triggered = True
        vel_missil_x = 1
    
    if pontos == -1:
        rodando = False
    
    #respawn
    if pos_nave_x == 50:
        pos_nave_x = respawn()[1]
        pos_nave_y = respawn()[0]
    
    if pos_missil_x == 1300:
        pos_missil_x, pos_missil_y, triggered, vel_missil_x= respawn_missil()
   
    if pos_nave_x == 50 or colisions():
        pos_nave_x = respawn()[0]
        pos_alien_y = respawn()[1]
    
    
    #posicao rect
    person_rect.y = pos_person_y
    person_rect.x = pos_person_x

    missil_rect.y = pos_missil_y
    missil_rect.x = pos_missil_x

    nave_rect.y = pos_nave_y
    nave_rect.x = pos_nave_x
     
     
    #movimento
    x-= 1
    pos_nave_x -=1

    pos_missil_x += vel_missil_x

    pygame.draw.rect(screen,(255,0,0), person_rect, 4)
    pygame.draw.rect(screen,(255,0,0), missil_rect, 4)
    pygame.draw.rect(screen,(255,0,0), nave_rect, 4)
    

    score = font.render(f' Pontos: {int(pontos)}', True, (0,0,0))
    screen.blit(score, (50,50))
    

    #rodar imagens do jogo
   
    screen.blit(nave, (pos_nave_x, pos_nave_y))
    screen.blit(missil,(pos_missil_x, pos_missil_y) )
    screen.blit(person, (pos_person_x, pos_person_y))
    
    
     
    
    pygame.display.update()

