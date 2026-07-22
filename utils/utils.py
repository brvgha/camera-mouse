import pyautogui
import cv2
import math
import pyautogui

DRAG_THRESHOLD = 0.05

def get_screen_dimensions():
    return pyautogui.size()

def move_to(x, y):
    pyautogui.moveTo(x, y)

def set_is_dragging(f_x, f_y, t_x, t_y):
    dist = math.sqrt(
                (f_x - t_x)**2 +
                (f_y - t_y)**2
            )
    return dist > DRAG_THRESHOLD

def mouse_click(is_right_click = False):
    pyautogui.click(button="right" if is_right_click else "left")

def calculate_dist(x1, y1, x2, y2):
    return math.sqrt(
                (x1 - x2)**2 +
                (y1 - y2)**2
            )

def tracking(frame, x, y, colour = (0,255,0)):
    '''
    Track the movement of the finger

    Args:
        frame: The frame to track the finger in
        x: The x-coordinate of the finger
        y: The y-coordinate of the finger
        colour: The colour of the circle
    Returns:
        The frame with the circle tracked
    '''
    return cv2.circle(
                frame,
                (
                    int(x * frame.shape[1]),
                    int(y * frame.shape[0])
                ),
                10,
                colour,
                -1
            )

def calculate_movement(x1,y1,x2,y2,x3,y3,x4,y4,x5,y5):
    '''
    Calculate the movement based on the average movement of the fingers

    Args:
        x1, y1: Coordinates of the index fingertip
        x2, y2: Coordinates of the thumb tip
        x3, y3: Coordinates of the middle finger tip
        x4, y4: Coordinates of the ring finger tip
        x5, y5: Coordinates of the little finger tip
    
    Returns:
        The movement of the index finger and thumb
    '''
    return ((x1+x2+x3+x4+x5)/5, (y1+y2+y3+y4+y5)/5)

def set_fingers(hand):
    fingertip = hand[8]
    thumb = hand[4]
    middle = hand[12]
    ring = hand[16]
    little = hand[20]
    wrist = hand[0]
    return fingertip, thumb, middle, ring, little, wrist

def set_fingers_coordinates(fingertip, thumb, middle, ring, little, wrist):
    return fingertip.x, fingertip.y, thumb.x, thumb.y, middle.x, middle.y, ring.x, ring.y, little.x, little.y, wrist.x, wrist.y

def set_screen_coordinates(x, y, screen_width, screen_height):
    return x * screen_width, y * screen_height
