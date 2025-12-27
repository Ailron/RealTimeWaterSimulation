import pygame
import math

####### Creation de l'interface et des constantes et variables générales #######
pygame.init()
WIDTH = 1280
HEIGHT = 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True
delta = 0
O = []

offset = 310


##############################################
m = 25
h = m/8
def m2px(x):
    return x*720/m
def px2m(x):
    return x*m/720

c = m2px(m/5)
#c = m2px(5)
k = (c*c)/(h*h)
print(c,h)
print(k)

def damping(x,d,r):
    return round(x*d,r)

####### Creation des Classes pour les cercles et l'eau #######

class Water:
    def __init__(self, master): # Initialisation de notre grille pour simuler notre eau
        self.master = master
        self.L = []
        self.V = []
        self.A = []
        self.h = h
        for i in range(int(WIDTH/h)):
            (self.L).append(0)
            (self.V).append(0)
            (self.A).append(0)

    def apply_force(self,f,j,delta):
        self.V[j] += f*delta

    def draw_line(self):
        for i in range (1,int(WIDTH/h)):
            pygame.draw.aaline(screen, (0, 0, 0),((i-1)*h,self.L[i-1]+offset),(i*h,self.L[i]+offset))

    def update_pos(self,damp,delta): # Mise à jour de notre grille
        At = (self.A).copy() # Creation de liste temporaire pour effectuer des changements sans utiliser nos nouvelles valeurs au fur et à mesure
        Vt = (self.V).copy()
        Lt = (self.L).copy()
        At[0] = k*(self.L[1]-self.L[0]) # Particularité sur la 1iere et derniere colonne .
        Vt[0] = Vt[0]+At[0]*delta
        Vt[0] = damping(Vt[0],damp,5)
        Lt[0] += Vt[0]*delta
        
        for i in range(1,int(WIDTH/h) -1): # 3ième Loi de Newton simplifiée sur toute les colonnes
            At[i] = k*(self.L[i-1]+self.L[i+1]-2*self.L[i])
            Vt[i] = Vt[i]+At[i]*delta
            Vt[i] = damping(Vt[i],damp,5)
            Lt[i] += Vt[i]*delta
            
        At[-1] = k*(self.L[-2]-self.L[-1])
        Vt[-1] = Vt[-1]+At[-1]*delta
        Vt[-1] = damping(Vt[-1],damp,5)
        Lt[-1] += Vt[-1]*delta

        self.A = At
        self.V = Vt
        self.L = Lt

class Object:
    def __init__(self, m,color, master,rayon, pos=[0,0]): # Initialisation des valeurs de notre boule
        self.master = master
        self.color = color
        self.rayon = rayon
        self.x = pos[0]
        self.y = pos[1]
        self.m = m
        self.velocity = [0,0]
        self.create_Object()
        self.area = 0
        self.time = 0

    def is_in_water(self): # Vérifie si notre boule est au contact de l'eau
        col = int(self.x/waterLine.h)
        return max(0,(px2m(self.y)+self.rayon)-(px2m(offset+waterLine.L[col])))

    def area_in_water(self): # Récupération du segment circulaire et d'autre valeur importante pour le reste
        col = int(self.x/waterLine.h)
        h = max(0,min(self.rayon*2,(px2m(self.y)+self.rayon)-(px2m(offset+waterLine.L[col]))))       
        d = self.rayon - h
        teta =2*math.acos(d/self.rayon)
        aire = (self.rayon**2)*(teta-math.sin(teta))/2
        return aire,teta,h

    def create_Object(self):# Rendu 2d de notre boule
        return pygame.draw.circle(self.master, self.color, (self.x, self.y),m2px(self.rayon)) 
    
    def apply_force(self,f,delta): # Ajout de force dans pour la 3ième Loi de Newton
        self.velocity[1] += f*delta

    def interact_with_water(self,delta): # Interaction de l'objet sur l'eau
        col = int(self.x/waterLine.h)
        aire,teta,hauteur = self.area_in_water() # Récupération du segment circulaire

        if teta> math.pi:
            c = m2px(self.rayon*2) # Longueur max de la corde du segment circulaire
        else:
            c = m2px(2*self.rayon*math.sin(teta/2)) # Longueur de la corde du segment circulaire
        if (hauteur < self.rayon*2):
            l = col+int((c/2)/h)-(col-int((c/2)/h))
            #print(len(waterLine.L))
            waterLine.apply_force(self.velocity[1]/(self.m*delta),col-int((c/2)/h)+ l//2,delta) # Force exercée par l'objet sur l'eau
            for j in range(col-int((c/2)/h),col+int((c/2)/h)): #Toute les rangées contenu dans l'objet
                long = self.rayon*math.sin((j-col-int((c/2)/h))*math.pi/l)
                waterLine.L[j] += long*(self.velocity[1]/self.m) # Rejeter l'eau contenue dans la boule en dehors
            self.area = aire
        return aire
    
    def update_pos(self): # PFD et ajout du delta h
        self.apply_force(9.81*self.m,delta) # Poids
        self.y += m2px(self.velocity[1]/self.m)*delta
        self.x += self.velocity[0]
        if self.y < m2px(self.rayon): # Limite de notre boule sur la surface de l'écran
            self.y = m2px(self.rayon)
            self.velocity[1] = 0
        if self.y > HEIGHT-m2px(self.rayon):
            self.y = HEIGHT-m2px(self.rayon)
            self.velocity[1] = 0
        if self.x < m2px(self.rayon):
            self.x = m2px(self.rayon)
            self.velocity[0] = 0
        if self.x > WIDTH-m2px(self.rayon):
            self.x = WIDTH-m2px(self.rayon)
            self.velocity[0] = 0
            
###########################################

def event_interaction():
    global running
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if pygame.mouse.get_pressed()[0]: # Faire apparaître une boule
            x,y = pygame.mouse.get_pos()
            select = False
            for i in O:
                rayon = m2px(i.rayon)
                if (i.x-rayon < x) and (i.x+rayon > x):
                    if (i.y-rayon < y) and (i.y+rayon > y):
                        select = True
                        i.x = x
                        i.y = y
            if not select:
                O.append(Object(10.97,(255,0,0,120),screen,2.5,[x,y])) 
    screen.fill((255,255,255))

waterLine = Water(screen) # Creation de la grille
w = 2*math.pi/180

while running:
    event_interaction() 
    waterLine.draw_line() # Rendu de l'eau
    for i in O:
        if i.is_in_water():
            aire = i.interact_with_water(delta) # Force appliqué sur l'eau par l'objet
            
            if i.velocity[1] > 0: # Force de frottement
                i.apply_force(-abs(3*math.pi*(i.velocity[1])*0.001*2*i.rayon), delta)
            else:
                i.apply_force(abs(3*math.pi*(i.velocity[1])*0.001*2*i.rayon), delta) 

            i.apply_force(-0.997*aire*9.81,delta) # Poussée d'archimède

        i.update_pos() # Mise à jour de la position de notre ième boules
        i.create_Object() # Rendu de notre ième boules

    waterLine.update_pos(0.98, delta) # Mise à jour de notre grille

    pygame.display.flip()
    delta = clock.tick(60)/1000 # limitation FPS à 60

pygame.quit()
