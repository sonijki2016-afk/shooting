import pgzrun,random,pyautogui
WIDTH,HEIGHT=pyautogui.size()
gun=Actor("gun")
gun.pos=50,HEIGHT//2
xp=0
cat_enemies=[]
bullets=[]
def create_cats():
    cat=Actor("cat.png")
    cat.pos=WIDTH-80,random.randint(50,HEIGHT-50)
    cat_enemies.append(cat)
def draw():
    screen.blit("field.png",(xp,0))
    gun.draw()
    for i in cat_enemies:
        i.draw()
    for i in bullets:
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
    for i in cat_enemies:
        i.x-=20  
        if i.x < 0:
            cat_enemies.remove(i)        
    for i in bullets:
        i.x+=20
        if i.x > WIDTH:
            bullets.remove(i)
        
def on_key_down (key):
    if key==keys.SPACE and len(bullets)<7:
        b=Actor("bullet.png")
        b.pos=gun.x+40,gun.y-20
        bullets.append(b)
clock.schedule_interval(create_cats,2.0)
pgzrun.go()