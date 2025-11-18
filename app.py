import pygame 
import random
import sys

pygame.init()

LARGURA = 600
ALTURA = 600
janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Capture os eggs!")

BRANCO = (255, 255, 255)

imagem_fundo = pygame.image.load("img/fundo.jpg")  # <-- coloque sua imagem aqui
imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA, ALTURA))

imagem_jogador = pygame.image.load("img/cesta3.png")
imagem_objeto = pygame.image.load("img/pixil-frame-0.png")
imagem_objeto2 = pygame.image.load("img/pixil-frame-0 (1).png")   # <-- NOVO OBJETO


imagem_jogador = pygame.transform.scale(imagem_jogador, (120, 120))
imagem_objeto = pygame.transform.scale(imagem_objeto, (90, 90))
imagem_objeto2 = pygame.transform.scale(imagem_objeto2, (80, 80))

jogador = imagem_jogador.get_rect(midbottom=(LARGURA // 2, ALTURA - 30))

objeto = imagem_objeto.get_rect(midtop=(random.randint(0, LARGURA - 40), 0))
objeto2 = imagem_objeto2.get_rect(midtop=(random.randint(0, LARGURA - 40), -250))  


vel_jogador = 8
vel_objeto = 7  
vel_objeto2 = 7

pontuacao = 0
fonte = pygame.font.Font(None, 40)

relogio = pygame.time.Clock()

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and jogador.left > 0:
        jogador.x -= vel_jogador
    if teclas[pygame.K_RIGHT] and jogador.right < LARGURA:
        jogador.x += vel_jogador

    objeto.y += vel_objeto
    objeto2.y += vel_objeto2

    if jogador.colliderect(objeto):
        pontuacao += 1
        vel_objeto += 0.4
        objeto.x = random.randint(0, LARGURA - objeto.width)
        objeto.y = 0

    if jogador.colliderect(objeto2):
        pontuacao += 1
        vel_objeto2 += 0.4
        objeto2.x = random.randint(0, LARGURA - objeto2.width)
        objeto2.y = 0

    if objeto.y > ALTURA or objeto2.y > ALTURA:
        rodando = False  

 
    janela.blit(imagem_fundo, (0, 0)) 
    janela.blit(imagem_jogador, jogador)
    janela.blit(imagem_objeto, objeto)
    janela.blit(imagem_objeto2, objeto2)

    texto = fonte.render(f"Pontuação: {pontuacao}", True, BRANCO)
    janela.blit(texto, (10, 10))

    pygame.display.flip()
    relogio.tick(30)

janela.blit(imagem_fundo, (0, 0))
mensagem = fonte.render(f"Perdeu! Pontuação: {pontuacao}", True, BRANCO)
janela.blit(mensagem, (LARGURA//6, ALTURA//2))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()
