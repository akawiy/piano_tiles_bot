# Fully made on July 14th, 2023
# To interrupt press and hold q
# Python 3.10
# May be a bit buggy

import pyautogui as pg
import keyboard as kb
import time


lines = [935, 1175, 1407, 1640]
color_value = 300
color_difference = 35
play_y = 200
start_y = 900
play_points = list([(line, play_y) for line in lines])
start_time = time.time()


def run() -> None:
    while True:
        # print(
        #     round(sum(pg.pixel(points[0][0], points[0][1])) / 3),
        #     round(sum(pg.pixel(points[1][0], points[1][1])) / 3),
        #     round(sum(pg.pixel(points[2][0], points[2][1])) / 3),
        #     round(sum(pg.pixel(points[3][0], points[3][1])) / 3),
        # )
        for i in range(4):
            point = play_points[i]
            if is_tile(point):
                pg.click(point[0], point[1] + 0.01 * (time.time() - start_time)**1)

        if kb.is_pressed("q"):
            raise SystemExit()
        elif kb.is_pressed("space"):
            start_playing()


def is_tile(point: tuple) -> bool:
    pixel = pg.pixel(point[0], point[1])
    return pixel[0] < 100

    # return abs(round(sum() / 3) - color_value) > 35
    # return color_value - round(sum(pg.pixel(point[0], point[1])) / 3) > color_difference


def start_playing() -> None:
    for i in list(range(play_y, start_y, 50))[::-1]:
        for j in range(4):
            point = (lines[j], i)
            if is_tile(point):
                pg.click(point)


def main() -> None:
    run()


if __name__ == '__main__':
    main()
