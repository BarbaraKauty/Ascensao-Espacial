
import pygame
import sys
import random

pygame.init()

LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Ascensão Espacial")
relogio = pygame.time.Clock()

fundo = pygame.image.load("assets/fundo.png").convert()
fundo = pygame.transform.scale(fundo, (LARGURA, ALTURA))
fundo_y =0

nave = pygame.image.load("assets/nave.png").convert_alpha()
nave = pygame.transform.scale(nave, (65, 55))
posicao_nave = nave.get_rect(center=(400, 530))

tiro_img = pygame.image.load("assets/tiro.png").convert_alpha()
tiro_img = pygame.transform.scale(tiro_img, (12, 35))
tiros = []

inimigo_img = pygame.image.load("assets/inimigo.png").convert_alpha()
inimigo_img = pygame.transform.scale(inimigo_img, (55, 55))
inimigos = []
tempo_inimigo = 0
explosoes = []

pontos = 0
vidas = 3
fonte = pygame.font.SysFont("arial", 28, bold=True)
fonte_grande = pygame.font.SysFont("arial", 48, bold=True)

estado = "MENU"

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if estado == "MENU" and evento.key == pygame.K_RETURN:
                estado = "JOGANDO"

            elif estado == "JOGANDO" and evento.key == pygame.K_SPACE:
                novo_tiro = tiro_img.get_rect(center=posicao_nave.midtop)
                tiros.append(novo_tiro)

            elif (estado == "VITORIA" or estado == "DERROTA") and evento.key == pygame.K_r:
                pontos = 0
                vidas = 3
                tiros.clear()
                inimigos.clear()
                explosoes.clear()
                posicao_nave.center = (400, 530)
                estado = "JOGANDO"
    fundo_y += 2
    if fundo_y >= ALTURA:
        fundo_y=0
    tela.blit(fundo, (0, fundo_y))
    tela.blit(fundo, (0, fundo_y - ALTURA))

    if estado == "MENU":
            titulo = fonte_grande.render("ASCENSÃO ESPACIAL", True, (255, 255, 100))
            cmd1 = fonte.render("Comandos: Setas (Esquerda / Direita) para mover", True, (255, 255, 255))
            cmd2 = fonte.render("Barra de Espaço para atirar", True, (255, 255, 255))  # Instrução 2
            objetivo = fonte.render("Objetivo: Destrua 100 meteoros para vencer!", True, (180, 255, 180))  
            iniciar = fonte.render("Pressione ENTER para começar", True, (100, 220, 255)) 

            tela.blit(titulo, (160, 140)) 
            tela.blit(cmd1, (100, 260))  
            tela.blit(cmd2, (230, 305))  
            tela.blit(objetivo, (145, 370))  
            tela.blit(iniciar, (210, 460))  

    elif estado == "JOGANDO":
            velocidade_inimigo = 4 + (pontos // 10)
            intervalo_inimigo = max(15,50 - (pontos // 10)* 4)

            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_LEFT] and posicao_nave.left > 0:
                posicao_nave.x -= 7
            if teclas[pygame.K_RIGHT] and posicao_nave.right < LARGURA:
                posicao_nave.x += 7

            tempo_inimigo += 1
            if tempo_inimigo >= intervalo_inimigo:
               pos_x = random.randint(40, LARGURA - 40)
               novo_inimigo = inimigo_img.get_rect(center=(pos_x, -30))
               inimigos.append(novo_inimigo)
               tempo_inimigo = 0


            for t in tiros[:]:
                 t.y -= 10
                 if t.bottom < 0:
                  tiros.remove(t)

            for ini in inimigos[:]:
                ini.y += velocidade_inimigo
                if ini.top > ALTURA:
                    inimigos.remove(ini)
                elif ini.colliderect(posicao_nave):
                   inimigos.remove(ini)
                   vidas -= 1
                else:
                    for t in tiros[:]:
                      if ini.colliderect(t):
                         explosoes.append([ini.centerx, ini.centery, 10])
                         inimigos.remove(ini)
                         tiros.remove(t)
                         pontos += 1
                         break

            if pontos >= 100:
               estado = "VITORIA"
            elif vidas <= 0:
               estado = "DERROTA"

            tela.blit(nave, posicao_nave)
            for t in tiros:
              tela.blit(tiro_img, t)
            for ini in inimigos:
               tela.blit(inimigo_img, ini)
            for exp in explosoes[:]:  
                pygame.draw.circle(tela, (255, 120, 0), (exp[0], exp[1]), exp[2])
                pygame.draw.circle(tela, (255, 255, 100), (exp[0], exp[1]), exp[2] // 2)
                exp[2] += 3
                if exp[2] > 38:
                    explosoes.remove(exp)

            texto_placar = fonte.render(f"Pontos: {pontos}   Vidas: {vidas}", True, (255, 255, 255))
            tela.blit(texto_placar, (20, 20))

    elif estado == "VITORIA":
        msg_vitoria = fonte_grande.render("PARABÉNS! VOCÊ VENCEU!", True, (100, 255, 100))
        msg_reiniciar = fonte.render("Pressione R para jogar novamente", True, (255, 255, 255))
        tela.blit(msg_vitoria, (105, 230))
        tela.blit(msg_reiniciar, (200, 320))

    elif estado == "DERROTA":
        msg_derrota = fonte_grande.render("GAME OVER! VOCÊ PERDEU!", True, (255, 90, 90))
        msg_reiniciar = fonte.render("Pressione R para tentar de novo", True, (255, 255, 255))
        tela.blit(msg_derrota, (95, 230))
        tela.blit(msg_reiniciar, (205, 320))

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()