from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving top')
    for x in range(50, 750, 5):
        draw_boy(x, 550)
    pass


def move_bottom():
    print('Moving bottom')
    for x in range(750, 50, -5):
        draw_boy(x, 50)
    pass


def move_right():
    print('Moving right')
    for y in range(550, 50, -5):
        draw_boy(750, y)
    pass


def move_left():
    print('Moving left')
    for y in range(50, 550, 5):
        draw_boy(50, y)
    pass


def move_rectangle():
    print("MOVING RECTANGLE")
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    print("MOVING CIRCLE")
    r = 250
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
    pass


def move_triangle():
    print("MOVING TRIANGLE")
    for i in range(0, 51):
        x = 50 + 350 / 50 * i
        y = 50 + 500 / 50 * i
        draw_boy(x, y)
    for i in range(0, 51):
        x = 400 + 350 / 50 * i
        y = 550 - 500 / 50 * i
        draw_boy(x, y)
    for i in range(0, 51):
        x = 750 - 700 / 50 * i
        draw_boy(x, 50)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


while True:
    move_circle()
    move_rectangle()
    move_triangle()
    break
    pass

close_canvas()
