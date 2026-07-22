
from modules.mouse_controller import MouseController
from utils.utils import (calculate_dist, get_screen_dimensions, set_screen_coordinates,
                         calculate_movement, set_fingers_coordinates, set_fingers, tracking)
from modules.gesture import GestureState
from modules.hand_tracker import HandTracker
from modules.smoothing import MovingAverage
import cv2


class CameraMouse:

    def __init__(self):
        self.tracker = HandTracker()
        self.smoother = MovingAverage(window_size=5)
        self.gesture = GestureState()
        self.mouse_controller = MouseController()
        self.screen_width, self.screen_height = get_screen_dimensions()
        self.camera = cv2.VideoCapture(0)
        # self.camera.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
        # self.camera.set(cv2.CAP_PROP_FPS, 60)
        self.pinch_threshold = 0.05

    def run(self):
        PINCH_THRESHOLD = self.pinch_threshold

        screen_width, screen_height = self.screen_width, self.screen_height

        camera = self.camera
        mouse_controller = self.mouse_controller

        while True:

            success, frame = camera.read()

            if not success:
                raise ValueError("Camera not found")

            # Mirror webcam
            frame = cv2.flip(frame, 1)

            results = self.tracker.detect(frame)

            if results.hand_landmarks:
                # First detected hand
                hand = results.hand_landmarks[0]

                # Index fingertip landmark
                fingertip, thumb, middle, ring, little, wrist = set_fingers(
                    hand
                )

                # Set the coordinates of the fingers
                f_x, f_y, t_x, t_y, m_x, m_y, r_x, r_y, l_x, l_y, w_x, w_y = set_fingers_coordinates(
                    fingertip,
                    thumb,
                    middle,
                    ring,
                    little,
                    wrist
                )

                move_x, move_y = calculate_movement(
                    f_x,
                    f_y,
                    t_x,
                    t_y,
                    m_x,
                    m_y,
                    r_x,
                    r_y,
                    l_x,
                    l_y
                )

                # Smooth the movement
                smooth_x, smooth_y = self.smoother.smooth((move_x, move_y))

                screen_x, screen_y = set_screen_coordinates(
                    smooth_x,
                    smooth_y,
                    screen_width,
                    screen_height
                )

                mouse_controller.move_to(
                    int(screen_x),
                    int(screen_y)
                )

                # Track the index finger movement
                tracking(frame, f_x, f_y, (0, 255, 0))
                # Track the thumb movement
                tracking(frame, t_x, t_y, (0, 0, 255))
                # Track the middle finger movement
                tracking(frame, m_x, m_y, (0, 255, 255))

                # Detect right pinch
                right_pinch = calculate_dist(
                    m_x,
                    m_y,
                    t_x,
                    t_y
                ) < PINCH_THRESHOLD

                # Detect left pinch
                left_pinch = calculate_dist(
                    f_x,
                    f_y,
                    t_x,
                    t_y
                ) < PINCH_THRESHOLD

                # Detect vertical movement of middle finger and index finger
                scrolling = calculate_dist(
                    0,
                    m_y,
                    0,
                    f_y
                ) < PINCH_THRESHOLD

                if scrolling:
                    action = self.gesture.scroll(scrolling)

                    if action == "START_SCROLL":
                        print("Starting scroll")
                        mouse_controller.start_scroll()

                    elif action == "SCROLLING":
                        mouse_controller.scroll(
                            int(screen_x),
                            int(screen_y)
                        )

                    elif action == "END_SCROLL":
                        print("Ending scroll")
                        mouse_controller.end_scroll()

                # Right click
                if right_pinch:
                    print(f"Right click detected")
                    mouse_controller.mouse_click(True)

                # Left click / drag
                else:
                    print(f"Left click / drag detected")
                    action = self.gesture.drag(left_pinch)

                    if action == "START_DRAG":

                        print("Starting drag")
                        mouse_controller.start_drag()

                    elif action == "DRAGGING":
                        mouse_controller.move_to(
                            int(screen_x),
                            int(screen_y)
                        )

                    elif action == "END_DRAG":
                        print("Ending drag")
                        mouse_controller.end_drag()

            cv2.imshow(
                "Camera Mouse",
                frame
            )

            if cv2.waitKey(1) == ord("q"):
                break

        camera.release()
        cv2.destroyAllWindows()
