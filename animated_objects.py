from tkinter import *
import time
from ball import Ball

window = Tk()

WİDTH = 500
HEİGHT = 600



canvas = Canvas(window,width=WİDTH,height=HEİGHT)
canvas.pack()

object1 = Ball(canvas,0,0,100,1,1,"green")
object2 = Ball(canvas,100,0,50,2,1,"blue")
object3 = Ball(canvas,50,50,150,2,3,"red")

while True:
    object1.move()
    object2.move()
    object3.move()
    window.update()
    time.sleep(0.01)



window.mainloop()