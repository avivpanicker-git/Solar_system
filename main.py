import pygame
import math

pygame.init()
WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation")

#COLOURS
black = (0,0,0)
yellow = (255,220,0)
blue = (50,100,255)
red = (255,100,50)
cream = (230, 210, 170)


centre_x = WIDTH // 2
centre_y = HEIGHT // 2
scale = 1e-9
dt = 60
MIN_dt = 60
MAX_dt = 10000

G = 6.67430e-11

#BODY DETAILS:
sun_mass = 2e30  
sun_position = (0, 0)
sun_velocity = (0,0)

earth_mass = 6e24  
earth_position = (1.5e11, 0)  
earth_velocity = (0,30000)

mars_mass = 6.39e23
mars_position = (2.279e11, 0)
mars_velocity = (0, 24000)

venus_mass = 4.867e24
venus_position = (1.082e11, 0)
venus_velocity = (0, 35000)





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


def calc_all_acceleration(bodies):
    accelerations = []
    for body in bodies:
        total_x_acceleration = 0
        total_y_acceleration = 0
        for other_body in bodies:
            if body == other_body:
                continue
            other_mass = other_body[0]
            other_pos = other_body[1]
            x_acceleration,y_acceleration = calc_acceleration(body[0],other_mass,body[1],other_pos)
            total_x_acceleration += x_acceleration
            total_y_acceleration += y_acceleration

        accelerations.append((total_x_acceleration,total_y_acceleration))
    return accelerations

def update_bodies(bodies,dt):
    accelerations = calc_all_acceleration(bodies)
    for body, acceleration in zip(bodies,accelerations):
        mass = body[0]
        pos = body[1]
        velocity = body[2]

        x_acceleration = acceleration[0]
        y_acceleration = acceleration[1]

        velocity_x = velocity[0] + x_acceleration*dt
        velocity_y = velocity[1] + y_acceleration*dt
        body_x = pos[0] + velocity_x*dt
        body_y = pos[1] + velocity_y*dt
        new_velocity = (velocity_x,velocity_y)
        new_pos = (body_x,body_y)

        body[1] = new_pos
        body[2] = new_velocity

bodies = [
    [sun_mass, sun_position, sun_velocity],
    [earth_mass, earth_position, earth_velocity],
    [mars_mass, mars_position, mars_velocity],
    [venus_mass,venus_position,venus_velocity]
]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                dt = min(dt * 2, MAX_dt)
            elif event.key == pygame.K_DOWN:
                dt = max(dt / 2, MIN_dt)

    update_bodies(bodies, dt)

    sun_position = bodies[0][1]
    earth_position = bodies[1][1]
    mars_position = bodies[2][1]
    venus_position = bodies[3][1]

    earth_x = earth_position[0]
    earth_y = earth_position[1]
    earth_screen_pos_x = centre_x + earth_x * scale
    earth_screen_pos_y = centre_y - earth_y * scale

    mars_x = mars_position[0]
    mars_y = mars_position[1]
    mars_screen_pos_x = centre_x + mars_x * scale
    mars_screen_pos_y = centre_y - mars_y * scale

    venus_x = venus_position[0]
    venus_y = venus_position[1]
    venus_screen_pos_x = centre_x + venus_x*scale
    venus_screen_pos_y = centre_y - venus_y * scale

    screen.fill(black)

    # Draw bodies
    sun_screen_x = centre_x + sun_position[0] * scale
    sun_screen_y = centre_y - sun_position[1] * scale

    pygame.draw.circle(screen, yellow, (int(sun_screen_x), int(sun_screen_y)), 35)
    pygame.draw.circle(screen, blue, (int(earth_screen_pos_x), int(earth_screen_pos_y)), 10)
    pygame.draw.circle(screen, red, (int(mars_screen_pos_x), int(mars_screen_pos_y)), 15)
    pygame.draw.circle(screen, cream, (int(venus_screen_pos_x), int(venus_screen_pos_y)), 8)

    pygame.display.flip()

pygame.quit()









