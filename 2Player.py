import pygame,random,pyautogui,time
pygame.init()
WIDTH,HEIGHT=pyautogui.size()
harry=pygame.transform.scale(pygame.image.load("harrypotter.jpeg"),(200,200))
vold=pygame.transform.scale(pygame.image.load("voldy.jpeg"),(200,200))
vold=pygame.transform.flip(vold,True,False)
castle=pygame.transform.scale(pygame.image.load("darkcastle.png"),(WIDTH+200,HEIGHT))
screen=pygame.display.set_mode((WIDTH,HEIGHT))
fence=pygame.transform.rotate(pygame.image.load("RainbowFence.png"),-90)
fence=pygame.transform.scale(fence,(80,HEIGHT*1.5))
border=pygame.Rect(WIDTH/2-40,0,80,HEIGHT)
star=pygame.transform.scale(pygame.image.load("starr.png"),(50,50))
skull=pygame.transform.scale(pygame.image.load("voldemort.png"),(50,50))


def draw(hr,vr,harrybullet,voldybullet,harrylives,voldylives):
    screen.fill("white")
    screen.blit(castle,(-100,0))
    # pygame.draw.rect(screen,"Red",hr)
    # pygame.draw.rect(screen,"Green",vr)
    screen.blit(harry,(hr.x,hr.y))
    screen.blit(vold,(vr.x-25,vr.y))
    screen.blit(fence,(border.x,border.y-400))
    for i in harrybullet:
         screen.blit(star,(i.x,i.y))
    for i in voldybullet:
        screen.blit(skull,(i.x,i.y))
    clr=None
    if harrylives==3:
         clr="green"
    elif harrylives==2:
         clr="yellow"
    else:
         clr="red"

    for i in range(harrylives):
        pygame.draw.rect(screen,clr,(50*(i+1),50,30,60))
    x=WIDTH-175

    if voldylives==3:
         clr="green"
    elif voldylives==2:
         clr="yellow"
    else:
         clr="red"

    for i in range(voldylives):
        pygame.draw.rect(screen,clr,(x+(i*50),50,30,60))
    
         
def handle_movement(keys,hr,vr):
    #  if hr.x>0 and hr.x+hr.width<border.x and hr.y>0 and hr.y+hr.height<HEIGHT:
    #     print("HELLOOOOO")
        if keys[pygame.K_w] and hr.y>0:
            hr.y-=20
        if keys[pygame.K_s] and hr.y+hr.height<HEIGHT:
            hr.y+=20
        if keys[pygame.K_a] and hr.x>0:
            hr.x-=20
        if keys[pygame.K_d] and hr.x+hr.width<border.x:
            hr.x+=20

        if keys[pygame.K_UP] and vr.y>0:
            vr.y-=20
        if keys[pygame.K_DOWN] and vr.y+vr.height<HEIGHT:
            vr.y+=20
        if keys[pygame.K_LEFT] and vr.x>border.x+border.width:
            vr.x-=20
        if keys[pygame.K_RIGHT] and vr.x+vr.width<WIDTH:
            vr.x+=20

def handle_bullets(hr,vr,harrybullet,voldybullet,harrylives,voldylives):
     for i in harrybullet:
          i.x=i.x+10

          if i.x>WIDTH:
               harrybullet.remove(i)
          if i.colliderect(vr):
               harrybullet.remove(i)
               voldylives-=1
     for i in voldybullet:
          i.x=i.x-10
          if i.x<0:
               voldybullet.remove(i)
          if i.colliderect(hr):
               voldybullet.remove(i)
               harrylives-=1
               continue
          for h in harrybullet:
               if h.colliderect(i):
                    harrybullet.remove(h)
                    voldybullet.remove(i)
                    break
     return harrylives,voldylives
def main(): 
    hr=pygame.Rect(0,HEIGHT/2-100,200,200)
    vr=pygame.Rect(WIDTH-200,HEIGHT/2-100,150,200)
    harrybullet=[]
    voldybullet=[]
    harrylives=3
    voldylives=3
    winner=None
    while True:
        draw(hr,vr,harrybullet,voldybullet,harrylives,voldylives)
        for i in pygame.event.get():
                # print(i)
                if i.type==pygame.QUIT:
                    pygame.quit()
                if i.type==pygame.KEYDOWN:
                    if i.key==pygame.K_LSHIFT:
                          if (len(harrybullet)>0 and harrybullet[-1].x>border.x) or len(harrybullet)==0:
                            bullet=pygame.Rect(hr.x+hr.width,hr.y+hr.height/2,50,50)
                            harrybullet.append(bullet)
                    if i.key==pygame.K_RSHIFT:
                          if (len(voldybullet)>0 and voldybullet[-1].x<border.x+border.width) or len(voldybullet)==0:
                            bullet=pygame.Rect(vr.x,vr.y+hr.height/2,50,50)
                            voldybullet.append(bullet)
                

        keys=pygame.key.get_pressed()
        handle_movement(keys,hr,vr)
        harrylives,voldylives=handle_bullets(hr,vr,harrybullet,voldybullet,harrylives,voldylives)
        if harrylives==0:
            winner="Voldemort Wins... muahahaha"
        if voldylives==0:
             winner="Harry Wins, YAYYY"
        if winner:
             pass
        pygame.display.update()

main()