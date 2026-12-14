import pygame
import math

pygame.init()
WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation")

black = (0,0,0)
yellow = (255,220,0)
blue = (50,100,255)




G = 6.67430e-11
sun_mass = 2e30  
sun_position = (0, 0)


earth_mass = 6e24  
earth_position = (1.5e11, 0)  
earth_velocity = 30000







#where pos1 is pos of accelerated body & pos2 is pos of attracting body:
def calc_acceleration(mass_of_accelerated_body,mass_of_attracting_body, position1, position2): 
    distance = math.sqrt((position1[0]-position2[0])**2 + (position1[1]-position2[1])**2)
    force = (G * mass_of_accelerated_body * mass_of_attracting_body) / distance **2 #F = (G * m1 * m2) / r^2
    acceleration = force / mass_of_accelerated_body   #f=ma
    return acceleration

a = calc_acceleration(earth_mass,sun_mass,earth_position,sun_position)
print(a)





running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(black)
    pygame.draw.circle(screen, yellow, (500,350), 35)
    pygame.draw.circle(screen, blue, (700, 350), 15)

    pygame.display.flip()

pygame.quit() 