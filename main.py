import pgzrun
import sys
import random
import pgzero.clock


WIDTH = 1000
HEIGHT = 500
TITLE = "Astro Evade"
FPS = 60

#actores y variables
mode="menu"

menu=Actor("menu")
play=Actor("jugar",center = (500,200))
cerrar=Actor("cerrar 2",center=(500, 300))
fondo=Actor("fondo")
char=Actor("char1", (50,450))
game_over=Actor("game over")
try_again=Actor("try again", center=(500,450))
win=Actor("win")
hp=1
puntos=0


meteoros=random.randint(10,15)
proyectiles=random.randint(3,5)
shields=1
lista_meteoros=[]
lista_proyectiles=[]
lista_escudos=[]

def rellenar():
    global meteoros
    global proyectiles
    global shields

    for i in range (meteoros):
        x= random.randint(50,9450)
        y= random.randint(-3000,-100)
        meteor1=Actor("meteoro2",(x,y))
        lista_meteoros.append(meteor1)
        
    
    for i in range (proyectiles):
        x= random.randint(1050,1200)
        y= random.randint(250,850)
        proyectil=Actor("proyectil",(x,y))
        lista_proyectiles.append(proyectil)
        
    
    for i in range (shields):
        x=random.randint(100,900)
        y=random.randint(100,400)
        shield=Actor("shield",(x,y))
        lista_escudos.append(shield)

rellenar() 
    







def draw():
    global mode
    global hp
    global puntos
    if mode == "menu":
        menu.draw()
        play.draw()
        cerrar.draw()

    elif mode =="game":
        fondo.draw()
        char.draw() 

        screen.draw.text( str(puntos),pos=(920,25) , color="white", fontsize=30)
        screen.draw.text( str(hp),pos=(120,25) , color="white", fontsize=30)

        for i in range(len(lista_meteoros)):
            lista_meteoros[i].draw()

        for i in range(len(lista_proyectiles)):
            lista_proyectiles[i].draw()

        for i in range(len(lista_escudos)):
            lista_escudos[i].draw()

    elif mode=="game_over":
        game_over.draw()
        try_again.draw()

    if mode=="you_win":
        win.draw()

    

   

    
        





def on_mouse_down(button,pos):
    global mode 
    global hp
    global puntos
    if mode=="menu" and cerrar.collidepoint(pos):
        sys.exit()
    if mode == "menu" and play.collidepoint(pos):
        mode="game"
    if mode=="game_over" and try_again.collidepoint(pos):
        mode="game"
        hp=1
        puntos=0
        lista_meteoros.clear()
        lista_proyectiles.clear()
        lista_escudos.clear()
        rellenar()

def update(dt):
    global mode
    global puntos
    colisiones()
    #controles
    if keyboard.d and char.x<950:
        char.x=char.x+12
        char.image="charright"
    if keyboard.a and char.x>50:
        char.x=char.x-12
        char.image="charleft"

    if keyboard.space and char.y>0:
        char.y=char.y-10
        animate(char,tween="bounce_end", duration=1, y=430)

    if puntos>=2500:
        mode="you_win"

    if mode=="game":

        pgzero.clock.schedule(meteor_move , 2)
        pgzero.clock.schedule(proyectil_move , 1)
        pgzero.clock.schedule(aumentar_puntos,  1)
        pgzero.clock.schedule(respawn_shields, 5)
    
    




def colisiones():
    global mode
    global hp
    
    for shield in lista_escudos:
        if char.colliderect(shield):
            hp=hp+1
            lista_escudos.remove(shield)
    
    for meteoro in lista_meteoros:
        if char.colliderect(meteoro):
            hp=hp-1
            lista_meteoros.remove(meteoro)
            if hp==0:
                mode = "game_over"

    for rayo in lista_proyectiles :
        if char.colliderect(rayo):
            hp=hp-1
            lista_proyectiles.remove(rayo)
            if hp==0:
                mode = "game_over"
    
    

    
    


    #meteoros
def meteor_move():
        
    for i in range(len(lista_meteoros)):

        if lista_meteoros[i].y<700:
            lista_meteoros[i].y += 5
        if lista_meteoros[i].y>=700:
            lista_meteoros.pop(i)
            meteorosv2()
            

    #proyectiles
def proyectil_move():
     
    for i in range(len(lista_proyectiles)):

        if lista_proyectiles[i].x>50:
            lista_proyectiles[i].x -= random.randint(1,4)
        if lista_proyectiles[i].x<=50:
            lista_proyectiles.pop(i)
            rayosv2()

def respawn_shields():
    if len(lista_escudos)<=1:
        escudosv2()

def rayosv2():
    x= random.randint(1050,1200)
    y= random.randint(250,450)
    proyectil=Actor("proyectil",(x,y))
    lista_proyectiles.append(proyectil)

def meteorosv2():
    x= random.randint(50,950)
    y= random.randint(-3000,-100)
    meteor1=Actor("meteoro2",(x,y))
    lista_meteoros.append(meteor1)

def aumentar_puntos():
    global puntos
    puntos=puntos+1
    
def escudosv2():
        x=random.randint(100,900)
        y=random.randint(100,400)
        shield=Actor("shield",(x,y))
        lista_escudos.append(shield)



pgzero.clock.schedule(escudosv2,  5)




pgzrun.go()