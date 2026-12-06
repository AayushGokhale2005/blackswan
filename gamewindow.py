import pygame as pg
import player
import stocks
import json
#Load settings.json file
with open("settings.json","r",encoding="utf-8") as settings_file:
    data = json.load(settings_file)

screen_res = tuple(data["screen_resolution"])
fps_target = int(data["fps_mode"])
pg.init()
screen = pg.display.set_mode(screen_res)
clock = pg.time.Clock()
running = True
dt = 0
player_pos = pg.Vector2(screen.get_width()/2,screen.get_height()/2)



#game loop
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill((50,50,50))
    pg.display.flip()
    dt = clock.tick(fps_target)/1000

pg.quit()
