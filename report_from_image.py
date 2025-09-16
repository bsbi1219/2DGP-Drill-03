from pico2d import *
import math

open_canvas()

# 이미지 로드
grass = load_image('grass.png')
character = load_image('character.png')

# 사각형 운동 함수들
def move_rectangle_top():
    """사각형 상단 - 왼쪽에서 오른쪽으로"""
    for x in range(50, 750, 5):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, 550)
        update_canvas()
        delay(0.01)

def move_rectangle_right():
    """사각형 우측 - 위에서 아래로"""
    for y in range(550, 90, -5):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(750, y)
        update_canvas()
        delay(0.01)

def move_rectangle_bottom():
    """사각형 하단 - 오른쪽에서 왼쪽으로 (400, 90까지)"""
    for x in range(750, 400, -5):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, 90)
        update_canvas()
        delay(0.01)

def move_rectangle_left():
    """사각형 좌측 - 아래에서 위로"""
    for y in range(90, 550, 5):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(50, y)
        update_canvas()
        delay(0.01)

def move_rectangle():
    """사각형 운동 전체"""
    move_rectangle_top()
    move_rectangle_right()
    move_rectangle_bottom()
    move_rectangle_left()

def move_circle():
    """원 운동 - (400, 90)에서 시작"""
    center_x, center_y = 400, 300
    radius = 210  # 반지름을 210으로 설정하여 (400, 90)에서 시작

    # (400, 90)에서 시작하는 각도 계산 (270도 = -90도)
    start_angle = 270

    for angle in range(start_angle, start_angle + 360, 2):
        radian = math.radians(angle)
        x = center_x + radius * math.cos(radian)
        y = center_y + radius * math.sin(radian)

        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        delay(0.01)

def move_from_circle_to_rectangle():
    """원 운동 끝에서 사각형 시작점으로 이동"""
    # (400, 90)에서 (50, 550)으로 이동
    for i in range(100):
        progress = i / 99.0
        x = 400 + (50 - 400) * progress
        y = 90 + (550 - 90) * progress

        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        delay(0.01)

# 메인 루프 - 사각형과 원 운동을 번갈아 무한 반복
running = True
while running:
    # 사각형 운동
    move_rectangle()

    # 원 운동 ((400, 90)에서 시작)
    move_circle()

    # 원 운동 끝에서 사각형 시작점으로 이동
    move_from_circle_to_rectangle()

close_canvas()
