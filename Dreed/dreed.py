import tkinter
import math
import random
import time
import sys
#
base = tkinter.Tk()
base.geometry("640x640+840+80")
base.title("dreed")
base.config(bg="#000000")
#
tk = tkinter.Toplevel()
tk.geometry("640x640+840+80")
tk.title("base")
tk.config(bg="#000000")

base.wm_attributes("-transparentcolor", "#000000")
print("To start game, after pressing enter, click the windows to make 'dreed' the top window and 'base' the bottom one.")
#
background = tkinter.PhotoImage(file="background.png")
back=tkinter.Label(base)
back.place(x=0,y=0,width=640,height=640)
back.config(image=background)
#
back=tkinter.Label(tk)
back.place(x=0,y=0,width=640,height=640)
back.config(image=background)
base.geometry("640x640+840+80")
#map basics
#0 no fly  1 hall  2 room  3 hangar  4 goal  5 player
world = [[0,0,0,0,0,0,0],
         [0,3,5,3,1,2,0],
         [0,1,0,0,0,1,0],
         [0,1,0,0,0,1,0],
         [0,2,1,2,1,2,0],
         [0,0,0,2,0,0,0],
         [0,3,1,2,0,0,0],
         [0,3,0,1,0,0,0],
         [0,3,0,2,1,2,0],
         [0,4,0,0,0,0,0],
         [0,0,0,0,0,0,0]]
prev_block = 3
encounter = False #this determines if the player can move between rooms
#you cant during an encounter
#images
b1 = tkinter.PhotoImage(file="b1.png")
b2 = tkinter.PhotoImage(file="b2.png")
bx = tkinter.PhotoImage(file="bx.png")
dr = tkinter.PhotoImage(file="dr.png")
drk = tkinter.PhotoImage(file="drk.png")
dsd1 = tkinter.PhotoImage(file="dsd1.png")
ig227_ = tkinter.PhotoImage(file="ig227.png")
pew = tkinter.PhotoImage(file="pew.png")
b1_ = tkinter.PhotoImage(file="b1_.png")
b2_ = tkinter.PhotoImage(file="b2_.png")
bx_ = tkinter.PhotoImage(file="bx_.png")
dr_ = tkinter.PhotoImage(file="dr_.png")
ig100_ = tkinter.PhotoImage(file="ig100_.png")
#
player = tkinter.PhotoImage(file="player.png")
#basic methods
def find_player_y():
  try:
    global world
    notfound = True
    i = 0
    while notfound:
        if 5 in world[i]:
            notfound = False
        else:
            i += 1
    return i
  except:
    return -1
def find_player_x(y):
  try:
    global world
    notfound = True
    i = 0
    while notfound:
        if world[y][i] == 5:
            notfound = False
        else:
            i += 1
    return i
  except:
    return -1
def voicelines():
    global prev_block
    y = find_player_y()
    x = find_player_x(y)
    north = world[y-1][x]
    south = world[y+1][x]
    east = world[y][x+1]
    west = world[y][x-1]
    if prev_block == 1:
        print("You enter a hallway")
        if north == 1:
            print("In the north, there is another hallway")
        elif north == 2:
            print("There is small room in the north")
        elif north == 3:
            print("A large room extends in the north")
        elif north == 4:
            print("A strange room sits to the north")
        elif north == 0:
            print("There is nothing but wall to the north")
        #
        if south == 1:
            print("In the south, there is another hallway")
        elif south == 2:
            print("There is small room in the south")
        elif south == 3:
            print("A large room extends in the south")
        elif south == 4:
            print("A strange room sits to the south")
        elif south == 0:
            print("There is nothing but wall to the south")
        #
        if east == 1:
            print("In the east, there is another hallway")
        elif east == 2:
            print("There is small room in the east")
        elif east == 3:
            print("A large room extends in the east")
        elif east == 4:
            print("A strange room sits to the east")
        elif east == 0:
            print("There is nothing but wall to the east")
        #
        if west == 1:
            print("In the west, there is another hallway")
        elif west == 2:
            print("There is small room in the west")
        elif west == 3:
            print("A large room extends in the west")
        elif west == 4:
            print("A strange room sits to the west")
        elif west == 0:
            print("There is nothing but wall to the west")
    elif prev_block == 2:
        print("You enter a small room")
        if north == 2:
            print("In the north, there is another small room")
        elif north == 1:
            print("A hallway sits to the north")
        elif north == 3:
            print("There is a large empty space to the north")
        elif north == 4:
            print("A strange room sits to the north")
        elif north == 0:
            print("A wall sits to the north")
        #
        if south == 2:
            print("In the south, there is another small room")
        elif south == 1:
            print("A hallway sits to the south")
        elif south == 3:
            print("There is a large empty space to the south")
        elif south == 4:
            print("A strange room sits to the south")
        elif south == 0:
            print("A wall sits to the south")
        #
        if east == 2:
            print("In the east, there is another small room")
        elif east == 1:
            print("A hallway sits to the east")
        elif east == 3:
            print("There is a large empty space to the east")
        elif east == 4:
            print("A strange room sits to the east")
        elif east == 0:
            print("A wall sits to the east")
        #
        if west == 2:
            print("In the west, there is another small room")
        elif west == 1:
            print("A hallway sits to the west")
        elif west == 3:
            print("There is a large empty space to the west")
        elif west == 4:
            print("A strange room sits to the west")
        elif west == 0:
            print("A wall sits to the west")
    elif prev_block == 3:
        print("You are in a hangar")
        if north == 3:
            print("In the north, the hangar continues")
        elif north == 1:
            print("A hallway extends to the north")
        elif north == 2:
            print("A smaller room sits to the north")
        elif north == 4:
            print("A strange room sits to the north")
        elif north == 0:
            print("The way is blocked to the north")
        #
        if south == 3:
            print("In the south, the hangar continues")
        elif south == 1:
            print("A hallway extends to the south")
        elif south == 2:
            print("A smaller room sits to the south")
        elif south == 4:
            print("A strange room sits to the south")
        elif south == 0:
            print("The way is blocked to the south")
        #
        if east == 3:
            print("In the east, the hangar continues")
        elif east == 1:
            print("A hallway extends to the east")
        elif east == 2:
            print("A smaller room sits to the east")
        elif east == 4:
            print("A strange room sits to the east")
        elif east == 0:
            print("The way is blocked to the east")
        #
        if west == 3:
            print("In the west, the hangar continues")
        elif west == 1:
            print("A hallway extends to the west")
        elif west == 2:
            print("A smaller room sits to the west")
        elif west == 4:
            print("A strange room sits to the west")
        elif west == 0:
            print("The way is blocked to the west")
    elif prev_block == 4:
        print("You enter a sort of throne room\nThere is a chair with something on it")
        if north == 0:
            print("There is no escape to the north")
        elif north == 1:
            print("A hallway extends to the north")
        elif north == 2:
            print("There is a more normal looking room in the north")
        elif north == 3:
            print("There is a hangar in the north")
        elif north == 4:
            print("An identical room sits to the north")
        #
        if south == 0:
            print("There is no escape to the south")
        elif south == 1:
            print("A hallway extends to the south")
        elif south == 2:
            print("There is a more normal looking room in the south")
        elif south == 3:
            print("There is a hangar in the south")
        elif south == 4:
            print("An identical room sits to the south")
        #
        if east == 0:
            print("There is no escape to the east")
        elif east == 1:
            print("A hallway extends to the east")
        elif east == 2:
            print("There is a more normal looking room in the east")
        elif east == 3:
            print("There is a hangar in the east")
        elif east == 4:
            print("An identical room sits to the east")
        #
        if west == 0:
            print("There is no escape to the west")
        elif west == 1:
            print("A hallway extends to the west")
        elif west == 2:
            print("There is a more normal looking room in the west")
        elif west == 3:
            print("There is a hangar in the west")
        elif west == 4:
            print("An identical room sits to the west")
    else:
        pass
    print("\n")
#
def up(e):
    global world
    global prev_block
    global encounter
    y = find_player_y()
    x = find_player_x(y)
    if world[y-1][x] != 0 and encounter == False:
        world[y][x] = prev_block
        prev_block = world[y-1][x]
        world[y-1][x] = 5
        print("You went north")
        start_encounter()
    else:
        print("You went nowhere")
    voicelines()
def down(e):
    global world
    global prev_block
    global encounter
    y = find_player_y()
    x = find_player_x(y)
    if world[y+1][x] != 0 and encounter == False:
        world[y][x] = prev_block
        prev_block = world[y+1][x]
        world[y+1][x] = 5
        print("You went south")
        start_encounter()
    else:
        print("You went nowhere")
    voicelines()
def left(e):
    global world
    global prev_block
    global encounter
    y = find_player_y()
    x = find_player_x(y)
    if world[y][x-1] != 0 and encounter == False:
        world[y][x] = prev_block
        prev_block = world[y][x-1]
        world[y][x-1] = 5
        print("You went west")
        start_encounter()
    else:
        print("You went nowhere")
    voicelines()
def right(e):
    global world
    global prev_block
    global encounter
    y = find_player_y()
    x = find_player_x(y)
    if world[y][x+1] != 0 and encounter == False:
        world[y][x] = prev_block
        prev_block = world[y][x+1]
        world[y][x+1] = 5
        print("You went east")
        start_encounter()
    else:
        print("You went nowhere")
    voicelines()




def distance(w1,w2,root):
    root.update()
    a = w1.winfo_x()
    b = w1.winfo_y()
    c = w2.winfo_x()
    d = w2.winfo_y()
    p = w1.winfo_width()
    q = w1.winfo_height()
    r = w2.winfo_width()
    s = w2.winfo_height()
    #
    p = p/2
    q = q/2
    r = r/2
    s = s/2
    #
    a = a+p
    c = c+r
    b = b+q
    d = d+s
    x = (c-a)
    y = (d-b)
    e = float(round(math.sqrt((x**2)+(y**2)),4))
    return e
ig_227_hp = 16
def move_widget(root,widget,change_x,change_y,speed,delay):
    root.update()
    #tkis is not reuseable
    global ig227_hp
    if widget == ig227:
      if ig227_hp <= 0:
        kill(ig227)

    #
    #this function moves a tkinter widget smoothly
    #parameter formats(tkinter window,widget name,int,int,int,int)
    #i dont need these parameters anymore
    init_x = widget.winfo_x()
    init_y = widget.winfo_y()
    width = widget.winfo_width()
    height = widget.winfo_height()
    #he he he
    speed = int(abs(speed)) 
    delay = int(abs(delay))
    widget.place(x=init_x,y=init_y,width=width,height=height)
    fin_x = init_x + change_x
    fin_y = init_y + change_y
    #are you ready for some nested functions?
    def move_x(positive):
        nonlocal widget

        global ig227_hp
        if widget == ig227:
          if ig227_hp <= 0:
            kill(ig227)

        
        nonlocal width
        nonlocal height 
        nonlocal init_x
        nonlocal init_y
        nonlocal fin_x
        nonlocal speed
        if positive == True: #positive determines moving up or down
            widget.place(x=init_x+1,y=init_y,width=width,height=height)
            init_x = init_x + 1 #changing stored x pos
        elif positive == False:
            widget.place(x=init_x-1,y=init_y,width=width,height=height)
            init_x = init_x - 1
        else:
            pass
        if init_x == fin_x:#checks if movement is complete
            pass
        else: #call function again if movement is incomplete
            base.after(speed,lambda:move_x(positive)) 
    def move_y(positive): # a copy of move x but for y      
        nonlocal widget

        global ig227_hp
        if widget == ig227:
          if ig227_hp <= 0:
            kill(ig227)

        
        nonlocal width
        nonlocal height
        nonlocal init_x
        nonlocal init_y
        nonlocal change_y
        nonlocal speed
        if positive == True:
            widget.place(x=init_x,y=init_y+1,width=width,height=height)
            init_y = init_y + 1
        elif positive == False:
            widget.place(x=init_x,y=init_y-1,width=width,height=height)
            init_y = init_y - 1
        else:
            pass
        if init_y == fin_y:
            pass
        else:
            base.after(speed,lambda:move_y(positive))
    #x section
    if change_x > 0:
        change_x = abs(change_x)
        base.after(delay,move_x(True))            
    elif change_x < 0:
        change_x = abs(change_x)
        base.after(delay,move_x(False))
    else:
        pass
    #y section
    if change_y > 0:
        change_y = abs(change_y)
        base.after(delay,move_y(True))
    elif change_y < 0:
        change_y = abs(change_y)
        base.after(delay,move_y(False))
    else:
        pass
    root.update()
    #end function


dreeds = 0
#create widgets
col = "#000000"
nic = tkinter.Label(base,bg=col,fg="#ffffff",text="nicks sprite dump (top secret)")
nic.place(x=800,y=375,height=20)
#
wala=tkinter.Label(tk,bg="#ffffff")
wala.place(x=800,y=400,width=48,height=48)
walb=tkinter.Label(tk,bg="#ffffff")
walb.place(x=800,y=400,width=48,height=48)
walc=tkinter.Label(tk,bg="#ffffff")
walc.place(x=800,y=400,width=48,height=48)
wald=tkinter.Label(tk,bg="#ffffff")
wald.place(x=800,y=400,width=48,height=48)
wale=tkinter.Label(tk,bg="#ffffff")
wale.place(x=800,y=400,width=48,height=48)
walf=tkinter.Label(tk,bg="#ffffff")
walf.place(x=800,y=400,width=48,height=48)
walg=tkinter.Label(tk,bg="#ffffff")
walg.place(x=800,y=400,width=48,height=48)
#
ig227=tkinter.Label(base,bg=col)
ig227.place(x=800,y=400,width=382,height=290)
ig227.config(image=ig227_)
#
b1a=tkinter.Label(base,bg=col)
b1a.place(x=800,y=400,width=68,height=100)
b1a.config(image=b1)
b1b=tkinter.Label(base,bg=col)
b1b.place(x=800,y=400,width=68,height=100)
b1b.config(image=b1)
b1c=tkinter.Label(base,bg=col)
b1c.place(x=800,y=400,width=68,height=100)
b1c.config(image=b1)
b1d=tkinter.Label(base,bg=col)
b1d.place(x=800,y=400,width=68,height=100)
b1d.config(image=b1)
b1e=tkinter.Label(base,bg=col)
b1e.place(x=800,y=400,width=68,height=100)
b1e.config(image=b1_)
b1f=tkinter.Label(base,bg=col)
b1f.place(x=800,y=400,width=68,height=100)
b1f.config(image=b1_)
b1g=tkinter.Label(base,bg=col)
b1g.place(x=800,y=400,width=68,height=100)
b1g.config(image=b1_)
#
b2a=tkinter.Label(base,bg=col)
b2a.place(x=800,y=400,width=98,height=102)
b2a.config(image=b2)
b2b=tkinter.Label(base,bg=col)
b2b.place(x=800,y=400,width=98,height=102)
b2b.config(image=b2)
b2c=tkinter.Label(base,bg=col)
b2c.place(x=800,y=400,width=98,height=102)
b2c.config(image=b2_)
b2d=tkinter.Label(base,bg=col)
b2d.place(x=800,y=400,width=98,height=102)
b2d.config(image=b2_)
#
dra=tkinter.Label(base,bg=col)
dra.place(x=800,y=400,width=148,height=138)
dra.config(image=dr)
drb=tkinter.Label(base,bg=col)
drb.place(x=800,y=400,width=148,height=138)
drb.config(image=dr_)

dsd=tkinter.Label(base,bg=col)
dsd.place(x=800,y=400,width=134,height=113)
dsd.config(image=dsd1)
#
drka=tkinter.Label(base,bg=col)
drka.place(x=800,y=400,width=32,height=41)
drka.config(image=drk)
drkb=tkinter.Label(base,bg=col)
drkb.place(x=800,y=400,width=32,height=41)
drkb.config(image=drk)

bxa=tkinter.Label(base,bg=col)
bxa.place(x=800,y=400,width=68,height=94)
bxa.config(image=bx)
bxb=tkinter.Label(base,bg=col)
bxb.place(x=800,y=400,width=68,height=94)
bxb.config(image=bx_)

ig100=tkinter.Label(base,bg=col)
ig100.place(x=800,y=400,width=112,height=146)
ig100.config(image=ig100_)
#
pewa=tkinter.Label(base,bg="#ffffff")
pewa.place(x=800,y=400,width=22,height=7)
pewa.config(image=pew)
pewb=tkinter.Label(base,bg="#ffffff")
pewb.place(x=800,y=400,width=22,height=7)
pewb.config(image=pew)
pewc=tkinter.Label(base,bg="#ffffff")
pewc.place(x=800,y=400,width=22,height=7)
pewc.config(image=pew)
pewd=tkinter.Label(base,bg="#ffffff")
pewd.place(x=800,y=400,width=22,height=7)
pewd.config(image=pew)
pewe=tkinter.Label(base,bg="#ffffff")
pewe.place(x=800,y=400,width=22,height=7)
pewe.config(image=pew)
pewf=tkinter.Label(base,bg="#ffffff")
pewf.place(x=800,y=400,width=22,height=7)
pewf.config(image=pew)
pewg=tkinter.Label(base,bg="#ffffff")
pewg.place(x=800,y=400,width=22,height=7)
pewg.config(image=pew)
pewh=tkinter.Label(base,bg="#ffffff")
pewh.place(x=800,y=400,width=22,height=7)
pewh.config(image=pew)
pewi=tkinter.Label(base,bg="#ffffff")
pewi.place(x=800,y=400,width=22,height=7)
pewi.config(image=pew)
pewj=tkinter.Label(base,bg="#ffffff")
pewj.place(x=800,y=400,width=22,height=7)
pewj.config(image=pew)
pewk=tkinter.Label(base,bg="#ffffff")
pewk.place(x=800,y=400,width=22,height=7)
pewk.config(image=pew)
pewl=tkinter.Label(base,bg="#ffffff")
pewl.place(x=800,y=400,width=22,height=7)
pewl.config(image=pew)
pewm=tkinter.Label(base,bg="#ffffff")
pewm.place(x=800,y=400,width=22,height=7)
pewm.config(image=pew)
pewn=tkinter.Label(base,bg="#ffffff")
pewn.place(x=800,y=400,width=22,height=7)
pewn.config(image=pew)
pewo=tkinter.Label(base,bg="#ffffff")
pewo.place(x=800,y=400,width=22,height=7)
pewo.config(image=pew)
pewp=tkinter.Label(base,bg="#ffffff")
pewp.place(x=800,y=400,width=22,height=7)
pewp.config(image=pew)
pewq=tkinter.Label(base,bg="#ffffff")
pewq.place(x=800,y=400,width=22,height=7)
pewq.config(image=pew)
pewr=tkinter.Label(base,bg="#ffffff")
pewr.place(x=800,y=400,width=22,height=7)
pewr.config(image=pew)
pews=tkinter.Label(base,bg="#ffffff")
pews.place(x=800,y=400,width=22,height=7)
pews.config(image=pew)
pewt=tkinter.Label(base,bg="#ffffff")
pewt.place(x=800,y=400,width=22,height=7)
pewt.config(image=pew)
pewu=tkinter.Label(base,bg="#ffffff")
pewu.place(x=800,y=400,width=22,height=7)
pewu.config(image=pew)
pewv=tkinter.Label(base,bg="#ffffff")
pewv.place(x=800,y=400,width=22,height=7)
pewv.config(image=pew)
peww=tkinter.Label(base,bg="#ffffff")
peww.place(x=800,y=400,width=22,height=7)
peww.config(image=pew)
pewx=tkinter.Label(base,bg="#ffffff")
pewx.place(x=800,y=400,width=22,height=7)
pewx.config(image=pew)
pewy=tkinter.Label(base,bg="#ffffff")
pewy.place(x=800,y=400,width=22,height=7)
pewy.config(image=pew)
pewz=tkinter.Label(base,bg="#ffffff")
pewz.place(x=800,y=400,width=22,height=7)
pewz.config(image=pew)
#thats a lot
dot=tkinter.Label(tk,bg=col)
dot.place(x=210,y=260,width=32,height=32)
dot.config(image=player)
#
invincible = True
hp = 8
def vincible():
  global invincible
  invincible = False
def invinc_frames():
  global invincible
  invincible = True
  base.after(500,vincible)
def die():
  print("GAME OVER!")
  e = input("Restart?")
  print("\n")
  global prev_block
  global world
  global encounter
  kill(b1a)
  kill(b1b)
  kill(b1c)
  kill(b1d)
  kill(b1e)
  kill(b1f)
  kill(b1g)
  kill(b2a)
  kill(b2b)
  kill(b2c)
  kill(b2d)
  kill(bxa)
  kill(bxb)
  kill(drka)
  kill(drkb)
  kill(dra)
  kill(drb)
  kill(dsd)
  kill(ig100)
  kill(ig227)
  world = [[0,0,0,0,0,0,0],
         [0,3,5,3,1,2,0],
         [0,1,0,0,0,1,0],
         [0,1,0,0,0,1,0],
         [0,2,1,2,1,2,0],
         [0,0,0,2,0,0,0],
         [0,3,1,2,0,0,0],
         [0,3,0,1,0,0,0],
         [0,3,0,2,1,2,0],
         [0,4,0,0,0,0,0],
         [0,0,0,0,0,0,0]]
  prev_block = 3
  global invincible
  print("Reset the windows so 'dreed' is on the top and 'base' is on the bottom")
  invincible = True
  encounter = False
  start_encounter()
  voicelines()
  base.after(10000,vincible)
def damage_check():
  #print("E")
  global hp
  global invincible
  if invincible == True:
    pass
  else:
    if (distance(dot,pewa,base) < 30) or (distance(dot,pewb,base) < 30) or (distance(dot,pewc,base) < 30) or (distance(dot,pewd,base) < 30) or (distance(dot,pewe,base) < 30) or (distance(dot,pewf,base) < 30) or (distance(dot,pewg,base) < 30) or (distance(dot,pewh,base) < 30) or (distance(dot,pewi,base) < 30) or (distance(dot,pewj,base) < 30) or (distance(dot,pewk,base) < 30) or (distance(dot,pewl,base) < 30) or (distance(dot,pewm,base) < 30) or (distance(dot,pewn,base) < 30) or (distance(dot,pewo,base) < 30) or (distance(dot,pewp,base) < 30) or (distance(dot,pewq,base) < 30) or (distance(dot,pewr,base) < 30) or (distance(dot,pews,base) < 30) or (distance(dot,pewt,base) < 30) or (distance(dot,pewu,base) < 30) or (distance(dot,pewv,base) < 30) or (distance(dot,peww,base) < 30) or (distance(dot,pewx,base) < 30) or (distance(dot,pewy,base) < 30) or (distance(dot,pewz,base) < 30) or (distance(dot,bxa,base) < 48) or (distance(dot,bxb,base) < 48) or (distance(dot,drka,base) < 24) or (distance(dot,drkb,base) < 24) or (distance(dot,ig100,base) < 100) or (distance(dot,ig227,base) < 200):
        hp += -1
        invinc_frames()
        if hp == 5:
          print("HP on 50%")
        elif hp == 3:
          print("HP low")
        elif hp == 2:
          print("HP critically low")
        elif hp == 0:
          hp = -1
          die()
        else:
          pass
  #and other stuff
  global dreeds
  global encounter
  global prev_block
  if dreeds > 0:
    encounter == True
  if dreeds <= 0:
    encounter = False
    dreeds = 0
    if prev_block == 4:
      print("You got what you came here for")
      print("The droids will not hinder you anymore")
      print("YOU WIN")
      end(0)
  base.after(100,damage_check)
damage_check()
#dreed hps
b1a_hp = 5
b1b_hp = 5
b1c_hp = 5
b1d_hp = 5
b1e_hp = 5
b1f_hp = 5
b1g_hp = 5
b2a_hp = 7
b2b_hp = 7
b2c_hp = 7
b2d_hp = 7
bxa_hp = 12
bxb_hp = 12
drka_hp = 4
drkb_hp = 4
dra_hp = 18
drb_hp = 18
dsd_hp = 15
ig100_hp = 20
ig227_hp = 32
#

def min1(dreed):
  
  dreed.place(x=800,y=400,width=dreed.winfo_width(),height=dreed.winfo_height())
  if in_world(dreed) == True:
    tk.after(100,lambda:min1(dreed))
def kill(dreed):
 if in_world(dreed) == True:
  global dreeds
  dreeds += -1
  dreed.place(x=800,y=400,width=dreed.winfo_width(),height=dreed.winfo_height())
  if in_world(dreed) == True:
    tk.after(100,lambda:min1(dreed))
  
def attack_mini(dreed,dreed_hp):
  if distance(dot,dreed,base) < 100:
    dreed_hp = dreed_hp - 1
  if dreed_hp <= 0:
    kill(dreed)
  return dreed_hp
def attack_midi(dreed,dreed_hp):
  if distance(dot,dreed,base) < 150:
    dreed_hp = dreed_hp - 1
  if dreed_hp <= 0:
    kill(dreed)
  return dreed_hp
def attack_maxi(dreed,dreed_hp):
  if distance(dot,dreed,base) < 300:
    dreed_hp = dreed_hp - 1
  if dreed_hp <= 0:
    kill(dreed)
  return dreed_hp
att = True
def att_():
  global att
  att = True
def attack(e):
 global att
 if att == True:
  global b1a_hp
  global b1b_hp
  global b1c_hp
  global b1d_hp
  global b1e_hp
  global b1f_hp
  global b1g_hp
  global b2a_hp
  global b2b_hp
  global b2c_hp
  global b2d_hp
  global bxa_hp
  global bxb_hp
  global dra_hp
  global drb_hp
  global drka_hp
  global drkb_hp
  global dsd_hp
  global ig100_hp
  global ig227_hp
  b1a_hp = attack_mini(b1a,b1a_hp)
  b1b_hp = attack_mini(b1b,b1b_hp)
  b1c_hp = attack_mini(b1c,b1c_hp)
  b1d_hp = attack_mini(b1d,b1d_hp)
  b1e_hp = attack_mini(b1e,b1e_hp)
  b1f_hp = attack_mini(b1f,b1f_hp)
  b1g_hp = attack_mini(b1g,b1g_hp)
  b2a_hp = attack_mini(b2a,b2a_hp)
  b2b_hp = attack_mini(b2b,b2b_hp)
  b2c_hp = attack_mini(b2c,b2c_hp)
  b2d_hp = attack_mini(b2d,b2d_hp)
  bxa_hp = attack_mini(bxa,bxa_hp)
  bxb_hp = attack_mini(bxb,bxb_hp)
  dra_hp = attack_midi(dra,dra_hp)
  drb_hp = attack_midi(drb,drb_hp)
  dsd_hp = attack_midi(dsd,dsd_hp)
  drka_hp = attack_mini(drka,drka_hp)
  drkb_hp = attack_mini(drkb,drkb_hp)
  ig100_hp = attack_midi(ig100,ig100_hp)
  ig227_hp = attack_maxi(ig227,ig227_hp)
  att = False
  base.after(100,att_)
base.bind("<KeyRelease-m>",attack)  

#
def goto(x,y): #used only below
    dot.place(x=x,y=y,width=dot.winfo_width(),height=dot.winfo_height())
def dot_up(e):
    y = dot.winfo_y()
    x = dot.winfo_x()
    move_widget(base,dot,0,-15,1,2)
    if ((distance(dot,wala,base) < 40)or(distance(dot,walb,base) < 40)or(distance(dot,walc,base) < 40)or(distance(dot,wald,base) < 40)or(distance(dot,wale,base) < 40)or(distance(dot,walf,base) < 40)or(distance(dot,walg,base) < 40))or dot.winfo_y() < 15:
        tk.after(10,lambda:goto(x,y))
        tk.after(20,lambda:goto(x,y))
base.bind("<KeyRelease-w>",dot_up)
#
def dot_down(e):
    y = dot.winfo_y()
    x = dot.winfo_x()
    move_widget(base,dot,0,15,1,1)
    if ((distance(dot,wala,base) < 40)or(distance(dot,walb,base) < 40)or(distance(dot,walc,base) < 40)or(distance(dot,wald,base) < 40)or(distance(dot,wale,base) < 40)or(distance(dot,walf,base) < 40)or(distance(dot,walg,base) < 40))or dot.winfo_y() > 485:
        tk.after(10,lambda:goto(x,y))
        tk.after(20,lambda:goto(x,y))
base.bind("<KeyRelease-s>",dot_down)
#
def dot_left(e):
    y = dot.winfo_y()
    x = dot.winfo_x()
    move_widget(base,dot,-15,0,1,1)
    if ((distance(dot,wala,base) < 40)or(distance(dot,walb,base) < 40)or(distance(dot,walc,base) < 40)or(distance(dot,wald,base) < 40)or(distance(dot,wale,base) < 40)or(distance(dot,walf,base) < 40)or(distance(dot,walg,base) < 40))or dot.winfo_x() < 25:
        tk.after(10,lambda:goto(x,y))
        tk.after(20,lambda:goto(x,y))
base.bind("<KeyRelease-a>",dot_left)
#
def dot_right(e):
    y = dot.winfo_y()
    x = dot.winfo_x()
    move_widget(base,dot,15,0,1,1)
    if ((distance(dot,wala,base) < 40)or(distance(dot,walb,base) < 40)or(distance(dot,walc,base) < 40)or(distance(dot,wald,base) < 40)or(distance(dot,wale,base) < 40)or(distance(dot,walf,base) < 40)or(distance(dot,walg,base) < 40))or dot.winfo_x() > 585:
        tk.after(10,lambda:goto(x,y))
        tk.after(20,lambda:goto(x,y))
base.bind("<KeyRelease-d>",dot_right)

def start_encounter(): 
    diff = random.randint(1,4)
    global dreeds
    global prev_block
    typ = prev_block
    #dreed hps
    global b1a_hp
    global b1b_hp
    global b1c_hp
    global b1d_hp
    global b1e_hp
    global b1f_hp
    global b1g_hp
    global b2a_hp
    global b2b_hp
    global b2c_hp
    global b2d_hp
    global bxa_hp
    global bxb_hp
    global dra_hp
    global drb_hp
    global drka_hp
    global drkb_hp
    global dsd_hp
    global ig100_hp
    global ig227_hp
    b1a_hp = 5
    b1b_hp = 5
    b1c_hp = 5
    b1d_hp = 5
    b1e_hp = 5
    b1f_hp = 5
    b1g_hp = 5
    b2a_hp = 7
    b2b_hp = 7
    b2c_hp = 7
    b2d_hp = 7
    bxa_hp = 12
    bxb_hp = 12
    drka_hp = 4
    drkb_hp = 4
    dra_hp = 18
    drb_hp = 18
    dsd_hp = 15
    ig100_hp = 20
    ig227_hp = 32
    #use zones to place blocks
    wala.place(x=random.randint(25,297),y=random.randint(15,165),width=48,height=48)
    walb.place(x=random.randint(297,570),y=random.randint(15,165),width=48,height=48)
    walf.place(x=random.randint(25,297),y=random.randint(315,465),width=48,height=48)
    walg.place(x=random.randint(297,570),y=random.randint(315,465),width=48,height=48)
    walc.place(x=random.randint(25,150),y=random.randint(165,315),width=48,height=48)
    wald.place(x=random.randint(260,388),y=random.randint(165,315),width=48,height=48)
    wale.place(x=random.randint(388,570),y=random.randint(165,315),width=48,height=48)
    #
    global encounter
    encounter = True
    global hp
    hp = 8
    if typ == 1:
        if diff == 1:
            dreeds = 6
            print("Battle droid blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            drb.place(x=400,y=30,width=148,height=138)
            base.update()
        elif diff == 2:
            dreeds = 8
            print("Commando droid blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            b1f.place(x=300,y=290,width=68,height=100)
            bxa.place(x=30,y=290,width=68,height=94)
            drb.place(x=400,y=30,width=148,height=138)
            base.update()
        elif diff == 3:
            dreeds = 11
            print("Super battle droid blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            b1f.place(x=300,y=290,width=68,height=100)
            b2b.place(x=30,y=290,width=98,height=102)
            b2d.place(x=400,y=390,width=98,height=102)
            b1c.place(x=170,y=40,width=68,height=100)
            b1d.place(x=170,y=400,width=68,height=100)
            b1e.place(x=400,y=20,width=68,height=100)
            base.update()
        elif diff == 4:
            dreeds = 13
            print("The droid army blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            b1f.place(x=300,y=290,width=68,height=100)
            b2b.place(x=30,y=290,width=98,height=102)
            b2d.place(x=400,y=390,width=98,height=102)
            b1c.place(x=170,y=40,width=68,height=100)
            b1d.place(x=170,y=400,width=68,height=100)
            b1e.place(x=400,y=20,width=68,height=100)
            bxa.place(x=200,y=290,width=68,height=94)
            bxb.place(x=500,y=20,width=68,height=94)
            base.update()
        else:
            pass
    elif typ == 2:
        if diff == 1:
            dreeds = 5
            print("Droideka blocks the way")
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            dra.place(x=80,y=100,width=148,height=138)
            drb.place(x=400,y=40,width=148,height=138)
            drka.place(x=300,y=400,width=31,height=41)
            base.update()
        elif diff == 2:
            dreeds = 7
            print("Dwarf spider droid blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b1b.place(x=30,y=300,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            drka.place(x=300,y=400,width=31,height=41)
            dsd.place(x=100,y=400,width=134,height=113)
            base.update()
        elif diff == 3:
            dreeds = 8
            print("DRK probe droid blocks the way")
            b1b.place(x=30,y=400,width=68,height=100)
            dsd.place(x=100,y=400,width=134,height=113)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            drka.place(x=300,y=400,width=31,height=41)
            drkb.place(x=300,y=200,width=31,height=41)
            ig227.place(x=570,y=180,width=382,height=290)
            bxa.place(x=200,y=290,width=68,height=94)
            base.update()
        elif diff == 4:
            dreeds = 10
            print("A lot of droids block the way")
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=300,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            drka.place(x=300,y=400,width=31,height=41)
            drkb.place(x=300,y=200,width=31,height=41)
            dra.place(x=80,y=100,width=148,height=138)
            drb.place(x=400,y=40,width=148,height=138)
            bxa.place(x=200,y=290,width=68,height=94)
            bxb.place(x=410,y=400,width=68,height=94)
            base.update()
        else:
            pass
    elif typ == 3:
        if diff == 1:
            dreeds = 9
            print("Magnaguard blocks the way")
            bxa.place(x=200,y=290,width=68,height=94)
            bxb.place(x=410,y=400,width=68,height=94)
            b1b.place(x=30,y=300,width=68,height=100)
            b1a.place(x=30,y=30,width=68,height=100)
            b2c.place(x=400,y=200,width=98,height=102)
            dsd.place(x=100,y=400,width=134,height=113)
            ig100.place(x=300,y=30,width=112,height=146)
            drka.place(x=300,y=400,width=31,height=41)
            dra.place(x=80,y=100,width=148,height=138)
            base.update()
        elif diff == 2:
            dreeds = 6
            print("Hailfire droid blocks the way")
            ig227.place(x=570,y=180,width=382,height=290)
            b1b.place(x=30,y=300,width=68,height=100)
            b1a.place(x=30,y=30,width=68,height=100)
            b2c.place(x=400,y=200,width=98,height=102)
            dsd.place(x=100,y=400,width=134,height=113)
            b1g.place(x=500,y=290,width=68,height=100)
            base.update()
        elif diff == 3:
            dreeds = 14
            print("A droid platoon blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b1b.place(x=30,y=400,width=68,height=100)
            b1g.place(x=500,y=290,width=68,height=100)
            b2a.place(x=80,y=100,width=98,height=102)
            b2c.place(x=400,y=200,width=98,height=102)
            b1f.place(x=300,y=290,width=68,height=100)
            b2b.place(x=30,y=290,width=98,height=102)
            b2d.place(x=400,y=390,width=98,height=102)
            b1c.place(x=170,y=40,width=68,height=100)
            b1d.place(x=170,y=400,width=68,height=100)
            b1e.place(x=400,y=20,width=68,height=100)
            drka.place(x=200,y=290,width=32,height=41)
            drkb.place(x=500,y=20,width=32,height=41)
            ig227.place(x=570,y=180,width=382,height=290)
            base.update()
        elif diff == 4:
            dreeds = 10
            print("The cavalry blocks the way")
            b1a.place(x=30,y=20,width=68,height=100)
            b2c.place(x=400,y=200,width=98,height=102)
            ig227.place(x=570,y=180,width=382,height=290)
            bxa.place(x=200,y=290,width=68,height=94)
            bxb.place(x=410,y=400,width=68,height=94)
            drka.place(x=100,y=100,width=32,height=41)
            drkb.place(x=500,y=20,width=32,height=41)
            ig100.place(x=300,y=30,width=112,height=146)
            dsd.place(x=100,y=400,width=134,height=113)
            b1b.place(x=30,y=300,width=68,height=100)
            base.update()
        else:
            pass
    elif typ == 4:
        dreeds = 12
        print("Your escape is blocked by droids\nYou found what you came here for")
        ig100.place(x=250,y=30,width=112,height=146)
        dsd.place(x=150,y=400,width=134,height=113)
        b1b.place(x=30,y=400,width=68,height=100)
        b1g.place(x=500,y=290,width=68,height=100)
        b2a.place(x=80,y=290,width=98,height=102)
        b2c.place(x=400,y=200,width=98,height=102)
        dra.place(x=80,y=100,width=148,height=138)
        drb.place(x=400,y=40,width=148,height=138)
        b1a.place(x=30,y=20,width=68,height=100)
        b1f.place(x=300,y=350,width=68,height=100)
        b2d.place(x=400,y=400,width=98,height=102)
        ig227.place(x=570,y=180,width=382,height=290)
        base.update()
    else:
        pass


#
def in_world(widget):
    if widget.winfo_x()>600 or widget.winfo_y()>500:
        return False
    else:
        return True
def go_back(widget):
    widget.place(x=800,y=400,width=widget.winfo_width(),height=widget.winfo_height())
    base.update()
def shoot(bullet,origin,direction,height_mod):
  if in_world(origin) == True:
    base.update()
    bullet.place(x=origin.winfo_x(),y=(origin.winfo_y()+height_mod+(origin.winfo_height()/2)),width=22,height=7)
    if direction == True:
        move_widget(base,bullet,600,0,2,1)
    elif direction == False:
        move_widget(base,bullet,-600,0,2,1)
    base.after(5000,lambda:go_back(bullet))
#movement time
def set_y_to_player(widget,speed):
    e = None
    while (not((distance(widget,b1a,base)<68 and distance(widget,b1a,base)!=0)or (distance(widget,b1b,base)<68 and distance(widget,b1b,base)!=0)or(distance(widget,b1c,base)<68 and distance(widget,b1c,base)!=0)or(distance(widget,b1d,base)<68 and distance(widget,b1d,base)!=0)or(distance(widget,b1e,base)<68 and distance(widget,b1e,base)!=0)or(distance(widget,b1f,base)<68 and distance(widget,b1f,base)!=0)or(distance(widget,b1g,base)<68 and distance(widget,b1g,base)!=0)or(distance(widget,b2a,base)<88 and distance(widget,b2a,base)!=0)or(distance(widget,b2b,base)<88 and distance(widget,b2b,base)!=0)or(distance(widget,b2c,base)<88 and distance(widget,b2c,base)!=0)or(distance(widget,b2d,base)<88 and distance(widget,b2d,base)!=0)or(distance(widget,bxa,base)<68 and distance(widget,bxa,base)!=0)or(distance(widget,bxb,base)<68 and distance(widget,bxb,base)!=0)or(distance(widget,dra,base)<138 and distance(widget,dra,base)!=0)or(distance(widget,drb,base)<138 and distance(widget,drb,base)!=0)or(distance(widget,dsd,base)<113 and distance(widget,dsd,base)!=0)or(distance(widget,drka,base)<32 and distance(widget,drka,base)!=0)or(distance(widget,drkb,base)<32 and distance(widget,drkb,base)!=0)or(distance(widget,ig100,base)<112 and distance(widget,ig100,base)!=0)or(distance(widget,ig227,base)<290 and distance(widget,ig227,base)!=0))and not((widget.winfo_y()<15) or (widget.winfo_y()+widget.winfo_height()>515) or (widget.winfo_x()<25) or (widget.winfo_x()+widget.winfo_width()>620))and not(abs(widget.winfo_y()-dot.winfo_y()) <5)):
        if widget.winfo_y() > dot.winfo_y():
            move_widget(base,widget,0,-2,speed,1)
            e = True
        elif widget.winfo_y() < dot.winfo_y():
            move_widget(base,widget,0,2,speed,1)
            e = False
        else:
            break
        base.update()
        if abs(widget.winfo_y()-dot.winfo_y()) < 8:
          break
        base.update()
    if e == True:
      move_widget(base,widget,0,10,speed,1)
    elif e == False:
      move_widget(base,widget,0,-10,speed,1)
    base.update()
#
def set_x_to_player(widget,speed):
    e = None
    while (not((distance(widget,b1a,base)<68 and distance(widget,b1a,base)!=0)or (distance(widget,b1b,base)<68 and distance(widget,b1b,base)!=0)or(distance(widget,b1c,base)<68 and distance(widget,b1c,base)!=0)or(distance(widget,b1d,base)<68 and distance(widget,b1d,base)!=0)or(distance(widget,b1e,base)<68 and distance(widget,b1e,base)!=0)or(distance(widget,b1f,base)<68 and distance(widget,b1f,base)!=0)or(distance(widget,b1g,base)<68 and distance(widget,b1g,base)!=0)or(distance(widget,b2a,base)<88 and distance(widget,b2a,base)!=0)or(distance(widget,b2b,base)<88 and distance(widget,b2b,base)!=0)or(distance(widget,b2c,base)<88 and distance(widget,b2c,base)!=0)or(distance(widget,b2d,base)<88 and distance(widget,b2d,base)!=0)or(distance(widget,bxa,base)<68 and distance(widget,bxa,base)!=0)or(distance(widget,bxb,base)<68 and distance(widget,bxb,base)!=0)or(distance(widget,dra,base)<138 and distance(widget,dra,base)!=0)or(distance(widget,drb,base)<138 and distance(widget,drb,base)!=0)or(distance(widget,dsd,base)<113 and distance(widget,dsd,base)!=0)or(distance(widget,drka,base)<32 and distance(widget,drka,base)!=0)or(distance(widget,drkb,base)<32 and distance(widget,drkb,base)!=0)or(distance(widget,ig100,base)<112 and distance(widget,ig100,base)!=0)or(distance(widget,ig227,base)<290 and distance(widget,ig227,base)!=0))and not((widget.winfo_y()<15) or (widget.winfo_y()+widget.winfo_height()>515) or (widget.winfo_x()<25) or (widget.winfo_x()+widget.winfo_width()>620))and not(abs(widget.winfo_y()-dot.winfo_y()) <5)):
        if widget.winfo_x() > dot.winfo_x():
            move_widget(base,widget,-2,0,speed,1)
            e = True
        elif widget.winfo_x() < dot.winfo_x():
            move_widget(base,widget,2,0,speed,1)
            e = False
        else:
            break
        base.update()
        if abs(widget.winfo_x()-dot.winfo_x()) < 8:
          break
        base.update()
    if e == True:
      move_widget(base,widget,10,0,speed,1)
    elif e == False:
      move_widget(base,widget,-10,0,speed,1)
    base.update()
#
def retreat(widget,speed,direc): #direc should be the way the droid is NOT facing (right true/left false)
    if direc == True:
        move_widget(base,widget,5,0,speed,1)
    else:
        move_widget(base,widget,-5,0,speed,1)
    base.update()
    e = 0
    while (not((distance(widget,b1a,base)<68 and distance(widget,b1a,base)!=0)or (distance(widget,b1b,base)<68 and distance(widget,b1b,base)!=0)or(distance(widget,b1c,base)<68 and distance(widget,b1c,base)!=0)or(distance(widget,b1d,base)<68 and distance(widget,b1d,base)!=0)or(distance(widget,b1e,base)<68 and distance(widget,b1e,base)!=0)or(distance(widget,b1f,base)<68 and distance(widget,b1f,base)!=0)or(distance(widget,b1g,base)<68 and distance(widget,b1g,base)!=0)or(distance(widget,b2a,base)<88 and distance(widget,b2a,base)!=0)or(distance(widget,b2b,base)<88 and distance(widget,b2b,base)!=0)or(distance(widget,b2c,base)<88 and distance(widget,b2c,base)!=0)or(distance(widget,b2d,base)<88 and distance(widget,b2d,base)!=0)or(distance(widget,bxa,base)<68 and distance(widget,bxa,base)!=0)or(distance(widget,bxb,base)<68 and distance(widget,bxb,base)!=0)or(distance(widget,dra,base)<138 and distance(widget,dra,base)!=0)or(distance(widget,drb,base)<138 and distance(widget,drb,base)!=0)or(distance(widget,dsd,base)<113 and distance(widget,dsd,base)!=0)or(distance(widget,drka,base)<32 and distance(widget,drka,base)!=0)or(distance(widget,drkb,base)<32 and distance(widget,drkb,base)!=0)or(distance(widget,ig100,base)<112 and distance(widget,ig100,base)!=0)or(distance(widget,ig227,base)<290 and distance(widget,ig227,base)!=0))and not((widget.winfo_y()<15) or (widget.winfo_y()+widget.winfo_height()>515) or (widget.winfo_x()<25) or (widget.winfo_x()+widget.winfo_width()>620))and not(abs(widget.winfo_y()-dot.winfo_y()) <5)):
        if widget.winfo_x() > dot.winfo_x():
            move_widget(base,widget,2,0,speed,1)
        elif widget.winfo_x() < dot.winfo_x():
            move_widget(base,widget,-2,0,speed,1)
        else:
            break
        base.update()
        e += 1
        if e > 600:
          break
    if direc == True:
        move_widget(base,widget,-5,0,speed,1)
    else:
        move_widget(base,widget,5,0,speed,1)
    base.update()


    
def lil_y_move(widget,speed,dist):
    goal = widget.winfo_y()+dist
    e = None
    while (not((distance(widget,b1a,base)<68 and distance(widget,b1a,base)!=0)or (distance(widget,b1b,base)<68 and distance(widget,b1b,base)!=0)or(distance(widget,b1c,base)<68 and distance(widget,b1c,base)!=0)or(distance(widget,b1d,base)<68 and distance(widget,b1d,base)!=0)or(distance(widget,b1e,base)<68 and distance(widget,b1e,base)!=0)or(distance(widget,b1f,base)<68 and distance(widget,b1f,base)!=0)or(distance(widget,b1g,base)<68 and distance(widget,b1g,base)!=0)or(distance(widget,b2a,base)<88 and distance(widget,b2a,base)!=0)or(distance(widget,b2b,base)<88 and distance(widget,b2b,base)!=0)or(distance(widget,b2c,base)<88 and distance(widget,b2c,base)!=0)or(distance(widget,b2d,base)<88 and distance(widget,b2d,base)!=0)or(distance(widget,bxa,base)<68 and distance(widget,bxa,base)!=0)or(distance(widget,bxb,base)<68 and distance(widget,bxb,base)!=0)or(distance(widget,dra,base)<138 and distance(widget,dra,base)!=0)or(distance(widget,drb,base)<138 and distance(widget,drb,base)!=0)or(distance(widget,dsd,base)<113 and distance(widget,dsd,base)!=0)or(distance(widget,drka,base)<32 and distance(widget,drka,base)!=0)or(distance(widget,drkb,base)<32 and distance(widget,drkb,base)!=0)or(distance(widget,ig100,base)<112 and distance(widget,ig100,base)!=0)or(distance(widget,ig227,base)<290 and distance(widget,ig227,base)!=0))and not((widget.winfo_y()<15) or (widget.winfo_y()+widget.winfo_height()>515) or (widget.winfo_x()<25) or (widget.winfo_x()+widget.winfo_width()>620))and not(abs(widget.winfo_y()-dot.winfo_y()) <5)):
        if goal > widget.winfo_y():
            move_widget(base,widget,0,2,speed,1)
            e = False
        elif goal < widget.winfo_y():
            move_widget(base,widget,0,-2,speed,1)
            e = True
        else:
            break
        base.update()
        if abs(widget.winfo_y()-goal) < 4:
          break
        base.update()
    if e == True:
      move_widget(base,widget,0,10,speed,1)
    elif e == False:
      move_widget(base,widget,0,-10,speed,1)
    base.update()


    
def lil_x_move(widget,speed,dist):
    goal = widget.winfo_x()+dist
    e = None
    while (not((distance(widget,b1a,base)<68 and distance(widget,b1a,base)!=0)or (distance(widget,b1b,base)<68 and distance(widget,b1b,base)!=0)or(distance(widget,b1c,base)<68 and distance(widget,b1c,base)!=0)or(distance(widget,b1d,base)<68 and distance(widget,b1d,base)!=0)or(distance(widget,b1e,base)<68 and distance(widget,b1e,base)!=0)or(distance(widget,b1f,base)<68 and distance(widget,b1f,base)!=0)or(distance(widget,b1g,base)<68 and distance(widget,b1g,base)!=0)or(distance(widget,b2a,base)<88 and distance(widget,b2a,base)!=0)or(distance(widget,b2b,base)<88 and distance(widget,b2b,base)!=0)or(distance(widget,b2c,base)<88 and distance(widget,b2c,base)!=0)or(distance(widget,b2d,base)<88 and distance(widget,b2d,base)!=0)or(distance(widget,bxa,base)<68 and distance(widget,bxa,base)!=0)or(distance(widget,bxb,base)<68 and distance(widget,bxb,base)!=0)or(distance(widget,dra,base)<138 and distance(widget,dra,base)!=0)or(distance(widget,drb,base)<138 and distance(widget,drb,base)!=0)or(distance(widget,dsd,base)<113 and distance(widget,dsd,base)!=0)or(distance(widget,drka,base)<32 and distance(widget,drka,base)!=0)or(distance(widget,drkb,base)<32 and distance(widget,drkb,base)!=0)or(distance(widget,ig100,base)<112 and distance(widget,ig100,base)!=0)or(distance(widget,ig227,base)<290 and distance(widget,ig227,base)!=0))and not((widget.winfo_y()<15) or (widget.winfo_y()+widget.winfo_height()>515) or (widget.winfo_x()<25) or (widget.winfo_x()+widget.winfo_width()>620))and not(abs(widget.winfo_x()-dot.winfo_x()) <5)):
        if goal > widget.winfo_x():
            move_widget(base,widget,2,0,speed,1)
            e = False
        elif goal < widget.winfo_x():
            move_widget(base,widget,-2,0,speed,1)
            e = True
        else:
            break
        base.update()
        if abs(widget.winfo_x()-goal) < 4:
          break
        base.update()
    if e == True:
      move_widget(base,widget,10,0,speed,1)
    elif e == False:
      move_widget(base,widget,-10,0,speed,1)
    base.update()
#



def hit_run(widget,speed,direc): #same direc as RETREAT
    set_x_to_player(widget,speed)
    base.after(4000,lambda:retreat(widget,speed,direc))
def ig227_return():
    ig227.place(x=570,y=dot.winfo_y()-145,width=382,height=290)
def ig227_sweep():
  global ig227_hp
  if in_world(ig227) == True and ig227_hp > 0:
    ig227.place(x=570,y=dot.winfo_y()-145,width=382,height=290)
    move_widget(base,ig227,-800,0,3,1)
    if ig227_hp > 0:
      base.after(12000,ig227_return)
    else:
      kill(ig227)
#
def b1move_a(dreed,direc,bullet):
  if in_world(dreed) == True:
    set_y_to_player(dreed,2)
  tk.after(random.randint(1000,2000),lambda:b1move_b(dreed,direc,bullet))
def b1move_b(dreed,direc,bullet):
  if in_world(dreed) == True:
    shoot(bullet,dreed,not(direc),0)
    tk.after(10,lambda:lil_x_move(dreed,2,random.randint(-75,75)))
  tk.after(random.randint(1000,3000),lambda:b1move_c(dreed,direc,bullet))
def b1move_c(dreed,direc,bullet):
  if in_world(dreed) == True:
   if distance(dreed,dot,base) < 150:
     retreat(dreed,2,direc)
   else:
     lil_y_move(dreed,2,random.randint(-50,50))
  tk.after(random.randint(2000,3000),lambda:b1move_a(dreed,direc,bullet))
#
def ig227_attack():
  if in_world(ig227) == True:
     base.after(1,lambda:shoot(pewu,ig227,False,50))
     base.after(301,lambda:shoot(pewv,ig227,False,30))
     base.after(601,lambda:shoot(peww,ig227,False,10))
     base.after(901,lambda:shoot(pewx,ig227,False,-10))
     base.after(1201,lambda:shoot(pewy,ig227,False,-30))
     base.after(1501,lambda:shoot(pewz,ig227,False,-50))
     if in_world(ig227) == True:
       base.after(4999,ig227_sweep)
  base.after(12000,ig227_attack)
#
def drmove_a(dreed,bul1,bul2,direc):
   if in_world(dreed) == True:
     set_y_to_player(dreed,2)
   base.after(random.randint(1000,2000),lambda:drmove_b(dreed,bul1,bul2,direc))
def drmove_b(dreed,bul1,bul2,direc):
  if in_world(dreed) == True:
    shoot(bul1,dreed,not(direc),20)
    shoot(bul2,dreed,not(direc),-20)
  base.after(random.randint(1000,3000),lambda:drmove_a(dreed,bul1,bul2,direc))
def dsd_move_a():
  if in_world(dsd) == True:
    set_y_to_player(dsd,2)
  base.after(random.randint(1000,2000),dsd_move_b)
def dsd_move_b():
  if in_world(dsd) == True:
    base.after(1,lambda:shoot(pewp,dsd,True,0))
    base.after(301,lambda:shoot(pewq,dsd,True,0))
    base.after(601,lambda:shoot(pewr,dsd,True,0))
  base.after(random.randint(1000,2000),dsd_move_a)  
def drkmove(drk):
  if in_world(drk) == True:
    set_y_to_player(drk,1)
  base.after(random.randint(1500,2500),lambda:set_x_to_player(drk,1))
  base.after(random.randint(4000,5000),lambda:drkmove(drk))
#
def bxmove_a(dreed,direc,bullet):
  if in_world(dreed) == True:
    set_y_to_player(dreed,1)
  tk.after(random.randint(1000,2000),lambda:bxmove_b(dreed,direc,bullet))
def bxmove_b(dreed,direc,bullet):
  if in_world(dreed) == True:
    shoot(bullet,dreed,not(direc),0)
    tk.after(10,lambda:lil_x_move(dreed,1,random.randint(-75,75)))
  tk.after(random.randint(1000,3000),lambda:bxmove_c(dreed,direc,bullet))
def bxmove_c(dreed,direc,bullet):
  if in_world(dreed) == True:
   if distance(dreed,dot,base) < 150:
     retreat(dreed,1,direc)
   else:
     lil_y_move(dreed,1,random.randint(-50,50))
  tk.after(random.randint(2000,3000),lambda:bxmove_d(dreed,direc,bullet))
def bxmove_d(dreed,direc,bullet):
  if in_world(dreed) == True:
    hit_run(dreed,1,direc)
  tk.after(random.randint(1000,2000),lambda:bxmove_a(dreed,direc,bullet))
#
def ig100move():
  if in_world(ig100) == True:
    set_y_to_player(ig100,1)
    base.after(random.randint(1000,2000),lambda:hit_run(ig100,1,True))
  base.after(random.randint(4000,5000),ig100move)
#
def end(e):
    tk.destroy()
    base.destroy()
    sys.exit()
base.bind("<KeyRelease-x>",end)
print("Press x to end game")
print("Welcome Jedi")
print("WARNING! REPEATED DEATHS MAY LEAD TO A SOFTLOCK")
print("THIS WILL APPEAR AS A ROOM THAT YOU CAN NOT LEAVE")
print("Mission report:\nYou have crash landed in a separatist vessel.\nYour goal is to eliminate all droids.\nThe volume of droids here is unknown but we know one thing:\nthese droids have been working on an electrical barrier\nthat they can cross but you can't. All we know\nabout it is that it is white.")
print("If you find yourself stuck inside one of these\nmove as fast as you can to break free.")
nothing = input("Press enter to begin - you will be launched into an encounter")
print("\n")
base.bind("<KeyRelease-i>",up)
base.bind("<KeyRelease-k>",down)
base.bind("<KeyRelease-j>",left)
base.bind("<KeyRelease-l>",right)
#
start_encounter()
voicelines()
print("You have 10s of invinciblilty")
base.after(10000,vincible)
#
base.after(0,lambda:b1move_a(b1a,False,pewa))
base.after(500,lambda:b1move_a(b1b,False,pewb))
base.after(1000,lambda:b1move_a(b1c,False,pewc))
base.after(1500,lambda:b1move_a(b1d,False,pewd))
base.after(2000,lambda:b1move_a(b1e,True,pewe))
base.after(2500,lambda:b1move_a(b1f,True,pewf))
base.after(3000,lambda:b1move_a(b1g,True,pewg))
base.after(3500,lambda:b1move_a(b2a,False,pewh))
base.after(4000,lambda:b1move_a(b2b,False,pewj))
base.after(4500,lambda:b1move_a(b2c,True,pewk))
base.after(5000,lambda:b1move_a(b2d,True,pewl))
#
base.after(5500,lambda:drmove_a(dra,pewl,pewm,False))
base.after(6000,lambda:drmove_a(drb,pewn,pewo,True))
base.after(6500,dsd_move_a)
base.after(7000,lambda:drkmove(drka))
base.after(7500,lambda:drkmove(drkb))
base.after(8000,lambda:bxmove_a(bxa,False,pews))
base.after(8500,lambda:bxmove_a(bxb,True,pewt))
base.after(9500,ig227_attack)
base.after(9000,ig100move)
#
print("Press t to pause, when paused enter 'continue' to resume\nand then set up the windows again")
def t(e):
  breakpoint()
base.bind("<KeyRelease-t>",t)
print("Last notes, an error means you win and\nyou should play my stolen soundtrack")
tkinter.mainloop()
