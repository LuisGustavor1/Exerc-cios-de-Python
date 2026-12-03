import pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('audio_projeto_loop.wav')
pygame.mixer.music.play(-1)
input('Pressione Enter para sair...')