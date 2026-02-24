import pgzrun
import random
WIDTH=500
HEIGHT=350
alien=Actor("alien")
alien.pos=100,100
message=""
score=0
def draw():
    screen.clear()
    screen.fill((255,165,0))
    alien.draw()
    screen.draw.text(message,center=(250,20),fontsize=30,color="black")
    screen.draw.text("score:{}".format(score),center=(450,20),fontsize=30,color="black")
def change_alien_position():
    alien.x=random.randint(50,450)
    alien.y=random.randint(50,300)
def on_mouse_down(pos):
    global message,score
    if alien.collidepoint(pos):
        message="good shot!"
        score+=1
        change_alien_position()
    else:
        message="you missed"
change_alien_position()
pgzrun.go()