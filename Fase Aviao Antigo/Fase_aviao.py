import pygame
import random
import Constantes

pygame.init()
class Fase1:
    def __init__(self, pos_person_x, pos_person_y, pos_nave_x, pos_nave_y, vel_missil_x, pos_missil_y, pos_missil_x):
        self.pos_person_x= pos_person_x
        self.pos_person_y= pos_person_y

        self.pos_nave_x= pos_nave_x
        self.pos_nave_y= pos_nave_y

        self.vel_missil_x = vel_missil_x
        self.pos_missil_x = pos_missil_x
        self.pos_missil_y = pos_missil_y

        self.pontos = 3

        self.triggered = False

        self.rodando = True

        self.font = pygame.font.SysFont('font/font.ttf', 50)

        self.person_rect = Constantes.person.get_rect()
        self.nave_rect = Constantes.nave.get_rect()
        self.missil_rect = Constantes.missil.get_rect()


    def respawn():
        x = 1350
        y = random.randint(1,640)
        return[x,y]


    def respawn_missil(self):
        self.triggered = False
        respawn_missil_x = self.pos_person_x
        respawn_missil_y = self.pos_person_y
        vel_x_missil = 0
        return [respawn_missil_x, respawn_missil_y, self.triggered, vel_x_missil]

    def colisions(self):
        if self.person_rect.colliderect(self.nave_rect) or self.nave_rect.x == 60:
            self.pontos -=1
            return True
        elif self.missil_rect.colliderect(self.nave_rect):
            self.pontos +=1
            return True
        else:
            return False
    def fase1rodando(self):
        while self.rodando:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.rodando = False

            Constantes.tela.blit(Constantes.fundo,(0,0))

            rel_x = x % Constantes.fundo.get_rect().width
            Constantes.tela.blit(Constantes.fundo, (rel_x - Constantes.fundo.get_rect().width,0))
            if rel_x < 1280:
                Constantes.tela.blit(Constantes.fundo, (rel_x,0))
            

            #teclas
            tecla = pygame.key.get_pressed()
            if tecla[pygame.K_UP] and self.pos_person_y > 1:
                self.pos_person_y -=1

                if not self.triggered:
                    self.pos_missil_y -=1
            
            if tecla[pygame.K_DOWN] and self.pos_person_y < 665:
                self.pos_person_y +=1

                if not self.triggered: 

                    self.pos_missil_y +=1
            
            if tecla[pygame.K_SPACE]:
                self.triggered = True
                self.vel_missil_x = 1
            
            if self.pontos == -1:
                self.rodando = False
            
            #fase.respawn
            if self.pos_nave_x == 50:
                self.pos_nave_x = fase.respawn()[0]
                self.pos_nave_y = fase.respawn()[1]
            
            if self.pos_missil_x == 1000:
                self.pos_missil_x, self.pos_missil_y, self.triggered, self.vel_missil_x= fase.respawn_missil()
                
        
            if self.pos_nave_x == 50 or fase.colisions():
                self.pos_nave_x = fase.respawn()[0]
                self.pos_nave_y = fase.respawn()[1]
            
            
            #posicao rect
            self.person_rect.y = self.pos_person_y
            self.person_rect.x = self.pos_person_x

            self.missil_rect.y = self.pos_missil_y
            self.missil_rect.x = self.pos_missil_x

            self.nave_rect.y = self.pos_nave_y
            self.nave_rect.x = self.pos_nave_x
            
            
            #movimento
            x-= 1
            self.pos_nave_x -=1

            self.pos_missil_x += self.vel_missil_x

            pygame.draw.rect(Constantes.tela,(255,0,0), self.person_rect, 4)
            pygame.draw.rect(Constantes.tela,(255,0,0), self.missil_rect, 4)
            pygame.draw.rect(Constantes.tela,(255,0,0), self.nave_rect, 4)
            

            score = self.font.render(f' Pontos: {int(self.pontos)}', True, (0,0,0))
            Constantes.tela.blit(score, (50,50))
            

            #rodar imagens do jogo
        
            Constantes.tela.blit(Constantes.nave, (self.pos_nave_x, self.pos_nave_y))
            Constantes.tela.blit(Constantes.missil,(self.pos_missil_x, self.pos_missil_y) )
            Constantes.tela.blit(Constantes.person, (self.pos_person_x, self.pos_person_y))
            
            
            
            
            pygame.display.update()
fase = Fase1()




