# Reproduz o arquivo de áudio picapau.mp3 usando pygame.

import pygame

pygame.mixer.init()
pygame.mixer.music.load('picapau.mp3')
pygame.mixer.music.play()
input()
pygame.event.wait()