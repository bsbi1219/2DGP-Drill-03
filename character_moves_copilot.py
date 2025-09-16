from pico2d import *
import math

# 게임 초기화
open_canvas(800, 600)
grass = load_image('grass.png')
character = load_image('character.png')

def draw_boy(x, y):
    clear_canvas()
    grass.draw(400, 300)
    character.draw(x, y)
    update_canvas()
    delay(0.01)

def move_rectangle():
    print("MOVING RECTANGLE")
    # 사각형 경로: (50, 50) -> (750, 50) -> (750, 550) -> (50, 550) -> (50, 50)

    # 아래쪽 변: (50, 50) -> (750, 50)
    for x in range(50, 750, 5):
        draw_boy(x, 50)

    # 오른쪽 변: (750, 50) -> (750, 550)
    for y in range(50, 550, 5):
        draw_boy(750, y)

    # 위쪽 변: (750, 550) -> (50, 550)
    for x in range(750, 50, -5):
        draw_boy(x, 550)

    # 왼쪽 변: (50, 550) -> (50, 50)
    for y in range(550, 50, -5):
        draw_boy(50, y)

def move_circle():
    print("MOVING CIRCLE")
    # 원의 중심: (400, 300), 반지름: 200
    center_x, center_y = 400, 300
    radius = 200

    # 0도부터 360도까지 원 운동
    for angle in range(0, 360, 2):
        radian = math.radians(angle)
        x = center_x + radius * math.cos(radian)
        y = center_y + radius * math.sin(radian)
        draw_boy(x, y)

def move_triangle():
    print("MOVING TRIANGLE")
    # 삼각형 꼭짓점: (400, 500), (200, 100), (600, 100)

    # 첫 번째 변: (400, 500) -> (200, 100)
    for t in range(0, 101, 2):
        x = 400 + (200 - 400) * t / 100
        y = 500 + (100 - 500) * t / 100
        draw_boy(x, y)

    # 두 번째 변: (200, 100) -> (600, 100)
    for t in range(0, 101, 2):
        x = 200 + (600 - 200) * t / 100
        y = 100
        draw_boy(x, y)

    # 세 번째 변: (600, 100) -> (400, 500)
    for t in range(0, 101, 2):
        x = 600 + (400 - 600) * t / 100
        y = 100 + (500 - 100) * t / 100
        draw_boy(x, y)

# 메인 실행
while True:
    move_rectangle()
    move_circle()
    move_triangle()

close_canvas()
