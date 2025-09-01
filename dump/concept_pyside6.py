import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Simple ground grid
def draw_landscape():
    glColor3f(0.2, 0.7, 0.2)
    glBegin(GL_LINES)
    for i in range(-50, 51):
        glVertex3f(i, 0, -50)
        glVertex3f(i, 0, 50)
        glVertex3f(-50, 0, i)
        glVertex3f(50, 0, i)
    glEnd()

# Simple square character
def draw_square(x, z, size=1):
    glColor3f(0.8, 0.2, 0.2)
    y = 0.5
    glBegin(GL_QUADS)
    glVertex3f(x-size, y, z-size)
    glVertex3f(x+size, y, z-size)
    glVertex3f(x+size, y, z+size)
    glVertex3f(x-size, y, z+size)
    glEnd()

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    gluPerspective(45, (display[0]/display[1]), 0.1, 100.0)
    glTranslatef(0.0, -2.0, -20)

    squares = {K_a: (0, 0), K_s: (5, -5), K_d: (-5, -5)}

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN and event.key in squares:
                # animate square - for now just raise it
                x, z = squares[event.key]
                squares[event.key] = (x, z-1)  # move it back a bit

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw_landscape()
        for (x, z) in squares.values():
            draw_square(x, z)

        pygame.display.flip()
        pygame.time.wait(10)

    pygame.quit()

if __name__ == "__main__":
    main()
