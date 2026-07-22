from utils.utils import calculate_dist
from utils.utils import set_screen_coordinates
from utils.utils import set_fingers_coordinates
from utils.utils import set_fingers
from utils.utils import calculate_movement
from utils.utils import mouse_click
from utils.utils import move_to
from utils.utils import get_screen_dimensions
from utils.utils import tracking
from modules.hand_tracker import HandTracker
from modules.smoothing import MovingAverage
import cv2


def run():
    tracker = HandTracker()
    smoother = MovingAverage(window_size=5)

    screen_width, screen_height = get_screen_dimensions()

    camera = cv2.VideoCapture(0)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    while True:

        success, frame = camera.read()

        if not success:
            raise ValueError("Camera not found")


        # Mirror webcam
        frame = cv2.flip(frame, 1)

        results = tracker.detect(frame)

        if results.hand_landmarks:
            # First detected hand
            hand = results.hand_landmarks[0]


            # Index fingertip landmark
            fingertip, thumb, middle, ring, little, wrist = set_fingers(hand)

            # Set the coordinates of the fingers
            f_x, f_y, t_x, t_y, m_x, m_y, r_x, r_y, l_x, l_y, w_x, w_y = set_fingers_coordinates(
                fingertip,
                thumb,
                middle,
                ring,
                little,
                wrist
            )

            # Convert the coordinates to screen coordinates
            fingertip_x, fingertip_y = set_screen_coordinates(f_x, f_y, screen_width, screen_height)
            thumb_x, thumb_y = set_screen_coordinates(t_x, t_y, screen_width, screen_height)
            middle_x, middle_y = set_screen_coordinates(m_x, m_y, screen_width, screen_height)
            ring_x, ring_y = set_screen_coordinates(r_x, r_y, screen_width, screen_height)
            little_x, little_y = set_screen_coordinates(l_x, l_y, screen_width, screen_height)
            wrist_x, wrist_y = set_screen_coordinates(w_x, w_y, screen_width, screen_height)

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
            smooth_x, smooth_y = smoother.smooth((move_x, move_y))

            move_to(
                int(smooth_x * screen_width),
                int(smooth_y * screen_height)
            )

            thumb_x = int(
                t_x * screen_width
            )

            thumb_y = int(
                t_y * screen_height
            )

            # Track the index finger movement
            tracking(frame, f_x, f_y, (0,255,0))
            # Track the thumb movement
            tracking(frame, t_x, t_y, (0,0,255))
            # Track the middle finger movement
            tracking(frame, m_x, m_y, (0,255,255))

            if calculate_dist(m_x, m_y, t_x, t_y) < 0.05:
                mouse_click(True)
            else:
                if calculate_dist(f_x, f_y, t_x, t_y) < 0.05:
                    mouse_click(False)
            
            


        cv2.imshow(
            "Camera Mouse",
            frame
        )

        if cv2.waitKey(1) == ord("q"):
            break


    camera.release()
    cv2.destroyAllWindows()