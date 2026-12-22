import pygame 
pygame.init()

# function plate - window, factor, resolution, *rest
# def growing_circle(window, factor, resolution, color='#000000'):
#     pass

def sliding_rect(window, factor, resolution, color='#000000'):
    pygame.draw.rect(window, color, (0,0,resolution.x*factor, resolution.y))

def growing_circle(window, factor, resolution, color='#000000'):
    pygame.draw.circle(window, color, resolution/2, factor*max(resolution.x, resolution.y)*1.3)

def sliding_bars(window, factor, resolution, color='#000000'):
    i = 0
    n = 4
    bar_width = resolution.x/n

    while(factor-i/n > 1/n):
        i+=1

    for k in range(i):
        ## drawing the already drawn bars
        pygame.draw.rect(window, color, (k*bar_width, 0, bar_width, resolution.y))

    dt = (factor - i/n)*n
    ## drawing the currently animated bar
    pygame.draw.rect(window, color, (i*bar_width, 0, bar_width, resolution.y*dt))
    