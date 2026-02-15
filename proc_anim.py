import pygame as pg
import math
import vector
from Segment import Segment

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
        
POINT_RADIUS = 20
LINE_THICKNESS = 10
COLOUR_BLUE = (0, 80, 190)
COLOUR_RED = (240, 40, 0)

angle_con = math.pi/4

pg.init()
screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
clock = pg.time.Clock()

def close():
    """
    Checks if game closing event has been triggered.
    :return bool: True if game closing event is triggered; otherise false.
    """
    for event in pg.event.get():
        # x-button has been pressed.
        if event.type == pg.QUIT:
            return True
        # Escape key has been pressed.
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                return True

    return False

def draw_segments(screen, seg_head):
    segment = seg_head
    while segment != None:
        pg.draw.circle(screen, COLOUR_BLUE, segment.position, POINT_RADIUS)
        if segment.parent != None:
            pg.draw.line(screen, COLOUR_BLUE, segment.position, segment.parent.position, LINE_THICKNESS)
            pg.draw.line(screen, COLOUR_RED, segment.position, vector.add(segment.position, vector.mul(segment.r/2, segment.get_direction())), LINE_THICKNESS)
        segment = segment.child

def move_segments(seg_head, point):
    seg_head.move_to_point(point)
    segment = seg_head.child
    while segment != None:
        segment.move_to_parent()
        segment = segment.child

def main():
    running = True

    seg_head = Segment(100, 100, 100, angle_con, angle_con)
    seg = seg_head
    for i in range(2):
        seg = seg.create_child((0, 1), 100, angle_con, angle_con)

    while running:
        if close():
            running = False

        mouse_pos = pg.mouse.get_pos()
        move_segments(seg_head, mouse_pos)

        screen.fill("wheat")
        draw_segments(screen, seg_head)

        pg.display.update()
        pg.display.flip()
        clock.tick(60)
    
    pg.quit()

if __name__ == "__main__":
    main()
