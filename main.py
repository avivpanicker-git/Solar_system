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

centre_x = WIDTH // 2
centre_y = HEIGHT // 2
scale = 1e-9
dt = 60
MIN_dt = 60
MAX_dt = 10000

G = 6.67430e-11
sun_mass = 2e30  
sun_position = (0, 0)


earth_mass = 6e24  
earth_position = (1.5e11, 0)  
earth_velocity = (0,30000)






#where pos1 is pos of accelerated body & pos2 is pos of attracting body:
def calc_acceleration(mass_of_accelerated_body,mass_of_attracting_body, position1, position2): 
    distance = math.sqrt((position1[0]-position2[0])**2 + (position1[1]-position2[1])**2)
    force = (G * mass_of_accelerated_body * mass_of_attracting_body) / distance **2 #F = (G * m1 * m2) / r^2
    acceleration = force / mass_of_accelerated_body   #f=ma
    
    dx = position2[0] - position1[0]
    dy = position2[1] - position1[1]
    x_acceleration = acceleration * (dx/distance)
    y_acceleration = acceleration * (dy/distance)
    return (x_acceleration,y_acceleration)

def update_body_pos(body_pos,body_velocity,body_mass,attracting_mass,attracting_pos,dt):
    body_x = body_pos[0]
    body_y = body_pos[1]
    body_vx = body_velocity[0]
    body_vy = body_velocity[1]
    x_acceleration,y_acceleration = calc_acceleration(body_mass, attracting_mass,body_pos,attracting_pos)
    body_vx += x_acceleration * dt     #v = u + at
    body_vy += y_acceleration * dt     
    body_x += body_vx * dt             #s = vt
    body_y += body_vy * dt
    body_pos = (body_x,body_y)
    body_velocity = (body_vx,body_vy)
    return body_pos , body_velocity
    

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    dt = min(dt*2,MAX_dt)       
                elif event.key == pygame.K_DOWN:
                    dt = max(dt/2,MIN_dt)
    earth_position, earth_velocity = update_body_pos(earth_position, earth_velocity,earth_mass,sun_mass,sun_position,dt)
    earth_x = earth_position[0]
    earth_y = earth_position[1]

    screen.fill(black)
    earth_screen_pos_x = centre_x + earth_x * scale
    earth_screen_pos_y = centre_y - earth_y * scale
    pygame.draw.circle(screen, yellow, (500,350), 35)
    pygame.draw.circle(screen, blue, (int(earth_screen_pos_x), int(earth_screen_pos_y)), 15)

    pygame.display.flip()
    

pygame.quit() 



def update_body_pos(body_pos,body_velocity,body_mass,attracting_mass,attracting_pos,dt):
    body_x = body_pos[0]
    body_y = body_pos[1]
    body_vx = body_velocity[0]
    body_vy = body_velocity[1]
    x_acceleration,y_acceleration = calc_acceleration(body_mass, attracting_mass,body_pos,attracting_pos)
    body_vx += x_acceleration * dt     #v = u + at
    body_vy += y_acceleration * dt     
    body_x += body_vx * dt             #s = vt
    body_y += body_vy * dt
    body_pos = (body_x,body_y)
    body_velocity = (body_vx,body_vy)
    return body_pos , body_velocity