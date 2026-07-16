import pygame,random,pyautogui,time
pygame.init()
WIDTH,HEIGHT=pyautogui.size()

screen=pygame.display.set_mode((WIDTH,HEIGHT))
galaxy=pygame.transform.scale(pygame.image.load("space.jpeg"),(WIDTH,HEIGHT))
spaceship=pygame.transform.scale(pygame.image.load("spaceship.png"),(200,200))
rocket=pygame.transform.scale(pygame.image.load("rocket.png"),(200,200))

def draw(sr,rr):
    screen.fill("white")
    screen.blit(galaxy,(-100,0))
    screen.blit(spaceship,(sr.x,sr.y))
    screen.blit(rocket,(rr.x-25,rr.y))

def main():
    #create rectangles
    while True:
        
        draw()
        pygame.display.update()
        for i in pygame.event.get():
            if i.type==pygame.QUIT:
              pygame.quit()


main()