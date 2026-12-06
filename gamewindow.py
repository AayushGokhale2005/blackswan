import pygame as pg
import player
import stocks
import json
import sys


#Load settings.json file
with open("settings.json","r",encoding="utf-8") as settings_file:
    data = json.load(settings_file)

screen_res = tuple(data["screen_resolution"])
fps_target = int(data["fps_mode"])

#initialize pg
pg.init()
screen = pg.display.set_mode(screen_res)
clock = pg.time.Clock()

#Global variables
font = pg.font.SysFont("dosis", 40)
WHITE = (255,255,255)
LIGHT = (170,170,170)
DARK = (100,100,100)
BG = (50,50,50)
dt = 0
player_pos = pg.Vector2(screen.get_width()/2,screen.get_height()/2)

def play():
    #game loop
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
        screen.fill(BG)
        pg.display.flip()
        dt = clock.tick(fps_target)/1000

    pg.quit()


#src of some of the code : Geek for Geeks
def main_menu():
    while True:

            screen.fill(BG)
            mouse = pg.mouse.get_pos()

            play_button = pg.Rect(300, 300, 140, 50)
            quit_button = pg.Rect(300, 380, 140, 50)

            pg.draw.rect(screen, LIGHT if play_button.collidepoint(mouse) else DARK, play_button)
            pg.draw.rect(screen, LIGHT if quit_button.collidepoint(mouse) else DARK, quit_button)

            play_text = font.render("Play", True, WHITE)
            quit_text = font.render("Quit", True, WHITE)

            screen.blit(play_text, (335, 305))
            screen.blit(quit_text, (335, 385))

            for event in pg.event.get():

                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()

                if event.type == pg.MOUSEBUTTONDOWN:

                    if play_button.collidepoint(mouse):
                        play()

                    if quit_button.collidepoint(mouse):
                        pg.quit()
                        sys.exit()

            pg.display.update()


main_menu()
