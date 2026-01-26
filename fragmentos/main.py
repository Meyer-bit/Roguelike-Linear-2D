import pygame
import constants
from character import Character


pygame.init()

#Configurações da tela
tela = pygame.display.set_mode((constants.LARGURA_TELA, constants.ALTURA_TELA))
pygame.display.set_caption("Fragmentos de um Passado")

#Ícone da janela
icone = pygame.image.load("assets/icon.png")
pygame.display.set_icon(icone)

#Relogio para controlar FPS 
relogio = pygame.time.Clock()


#Variáveis de movimento do personagem
mover_esquerda = False
mover_direita = False   
mover_cima = False
mover_baixo = False


#Criar personagem
personagem = Character(100, 100)


#Loop principal
rodar = True
while rodar:

    #controlar FPS
    relogio.tick(constants.FPS)

    tela.fill(constants.FUNDO) 

    #Calcular movimento do personagem
    dx = 0
    dy = 0
    if mover_esquerda == True:
        dx = -constants.VELOCIDADE
    if mover_direita == True:
        dx = constants.VELOCIDADE
    if mover_cima == True:
        dy = -constants.VELOCIDADE
    if mover_baixo == True:
        dy = constants.VELOCIDADE

    #Mover personagem
    personagem.move(dx, dy)



    #Desenhar personagem na tela   
    personagem.draw(tela)
    



    #Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodar = False

    #Receber teclas pressionadas
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                mover_esquerda = True
            if event.key == pygame.K_d:
                mover_direita = True
            if event.key == pygame.K_w:
                mover_cima = True
            if event.key == pygame.K_s:
                mover_baixo = True


        #Receber teclas soltas
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                mover_esquerda = False
            if event.key == pygame.K_d:
                mover_direita = False
            if event.key == pygame.K_w:
                mover_cima = False
            if event.key == pygame.K_s:
                mover_baixo = False



    pygame.display.update()


pygame.quit()
    