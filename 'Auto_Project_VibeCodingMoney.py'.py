import pyautogui
import keyboard
import time

load = 5
time_to_click = 0.35

stop_all = 0
startt = 1

# while True:
#     keyboard.wait("R")
#     posX, posY = pyautogui.position()
#     print(f"{posX},", posY, pyautogui.pixel(posX, posY))


def stop():
    global stop_all
    if keyboard.is_pressed("M"):
        while True:
            if keyboard.is_pressed("R"):
                break
            if keyboard.is_pressed("0"):
                stop_all = 1
                break


def start():
    pyautogui.leftClick(828, 1034)
    time.sleep(1.3)

    pyautogui.moveTo(1082, 262)
    pyautogui.mouseDown(button="left")

    pyautogui.moveTo(1158, 100)
    time.sleep(0.4)
    pyautogui.mouseUp(button="left")

    pyautogui.moveTo(1268, 764)
    pyautogui.mouseDown(button="left")

    pyautogui.moveTo(1918, 1078)
    pyautogui.mouseUp(button="left")

    pyautogui.moveTo(1640, 322)

    time.sleep(load)

    pyautogui.moveTo(1911, 331)
    pyautogui.mouseDown(button="left")

    pyautogui.moveTo(1911, 535)
    pyautogui.mouseUp(button="left")

    pyautogui.moveTo(1640, 322)

def code():
    while stop_all != 1:


        if pyautogui.pixel(1798, 748) == (24, 56, 71):
            pyautogui.leftClick(1798, 748)
            pyautogui.leftClick(1742, 861)
            pyautogui.leftClick(1443, 669)
            pyautogui.leftClick(1640, 322)
        else:
            pyautogui.leftClick(1640, 322)
            time.sleep(time_to_click)

        stop()


def token():
    proverka = (1857, 622, (19, 45, 60))
    buy = (1090, 872, (17, 138, 188))
    next_page = (1839, 398, (121, 165, 188))

    while stop_all != 1:

        if pyautogui.pixel(proverka[0], proverka[1]) == proverka[2]:
            pyautogui.leftClick(buy[0], buy[1])
        else:
            pyautogui.leftClick(next_page[0], next_page[1])
            time.sleep(0.3)

        stop()

keyboard.wait("ctrl")
start()

while True:
    if keyboard.is_pressed("1") or startt == 1:
        stop_all = 0
        startt = 0
        code()
    if keyboard.is_pressed("2"):
        stop_all = 0
        token()











