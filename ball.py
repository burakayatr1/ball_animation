class Ball:
    def __init__(self,canvas,x,y,n,xv,yv,color):
        self.canvas = canvas
        self.object = canvas.create_oval(x,y,n,n,fill=color)
        self.xv = xv
        self.yv = yv


    def move(self):
        coordinates = self.canvas.coords(self.object)
        #print(coordinates)
        if(coordinates[2]>=(self.canvas.winfo_width()) or coordinates[0]<0):
            self.xv = -self.xv
        if (coordinates[3]>=(self.canvas.winfo_height()) or coordinates[1]<0):
            self.yv = -self.yv
        self.canvas.move(self.object,self.xv,self.yv)
        
    