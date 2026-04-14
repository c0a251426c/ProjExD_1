import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg") #練習1
    kk_img = pg.image.load("fig/3.png") #練習3
    kk_img = pg.transform.flip(kk_img,True,False)
    kk_rct = kk_img.get_rect() #練習10
    kk_rct.center = 300,200
    bg2_img = pg.transform.flip(bg_img,True,False) #練習8
    tmr = 0
    x_m = -1
    y_m = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return
        x = tmr%3200 #練習6,練習9
        key_lst = pg.key.get_pressed()
        if key_lst[pg.K_UP]:
            y_m -= 1
        if key_lst[pg.K_DOWN]:
            y_m += 1
        if key_lst[pg.K_LEFT]:
            x_m -= 2
        if key_lst[pg.K_RIGHT]:
            x_m += 2
        kk_rct.move_ip((x_m,y_m))
        screen.blit(bg_img, [-x, 0])  #練習2
        screen.blit(bg2_img,[-x+1600,0]) #練習7,練習8
        screen.blit(bg_img,[-x+3200,0])
        screen.blit(kk_img, kk_rct)  #練習4,練習10
        pg.display.update()
        tmr += 1   
        x_m = -1
        y_m = 0     
        clock.tick(200) #練習6


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()