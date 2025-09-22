import shape
import pygame
import random
from time import sleep

# 画面の初期化
screen = shape.init()


while True:
    shape.clear(screen)
#--------------
# ↑ 準備コード ↑
#--------------

# ここにプログラムを書いてね


#--------------
# ↓ 準備コード ↓
#--------------
    shape.handle_events()
    pygame.display.flip()
