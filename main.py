# Made on Feb 7, 2026
# v1 remake after 2.5 years
# Python 3.12
# Press Space to start, press and hold Q to interrupt

import pyautogui as pg
import keyboard as kb

from config import *

running: bool = False


def is_tile(point: tuple) -> bool:
    pixel: tuple[int, int, int] = pg.pixel(point[0], point[1])

    return pixel[0] < 100


def scan(y: int = PLAY_Y) -> None:
    for x in LINES:
        if is_tile((x, y)):
            pg.click(x, y)


def start_playing() -> None:
    for y in reversed(range(PLAY_Y, START_Y, 50)):
        scan(y)


def run() -> None:
    global running

    start_playing()

    while running:
        scan(PLAY_Y)
        if kb.is_pressed("q"):
            running = False


def main() -> None:
    global running

    while True:
        while not kb.is_pressed("space"):
            pass
        running = True
        run()


if __name__ == "__main__":
    main()

