import pgzrun,random,pyautogui
WIDTH,HEIGHT=pyautogui.size()
gun=Actor("gun")
gun.pos=50,HEIGHT//2
xp=0
cat_enemies=[]
def create_cats():
    cat=Actor("cat.png")
    cat.pos=WIDTH-80,random.randint(50,HEIGHT-50)
    cat_enemies.append(cat)
def draw():
    screen.blit("field.png",(xp,0))
    gun.draw()
    for i in cat_enemies:
        i.draw()
def update():
   global xp
   xp=xp-10
   if xp < -WIDTH:
       xp=0
   if keyboard.up and gun.y > 50 :
       gun.y -=20
   if keyboard.down and gun.y < HEIGHT-80 :
       gun.y +=20
   create_cats()

pgzrun.go()