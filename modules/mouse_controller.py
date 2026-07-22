import pyautogui
import pyautogui


class MouseController:
    def __init__(self):
        pass

    def move_to(self, x, y):
        pyautogui.moveTo(x, y)

    def start_drag(self):
        pyautogui.mouseDown()

    def end_drag(self):
        pyautogui.mouseUp()

    def start_scroll(self):
        pyautogui.scroll(10)

    def end_scroll(self):
        pyautogui.scroll(-10)

    def scroll(self, x, y):
        pyautogui.scroll(y)

    def mouse_click(self, is_right_click=False):
        pyautogui.click(button="right" if is_right_click else "left")
