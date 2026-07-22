import cv2
import mediapipe as mp
import pyautogui


# Setup MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)


# Get screen dimensions
screen_width, screen_height = pyautogui.size()


# Start webcam
camera = cv2.VideoCapture(0)


while True:

    success, frame = camera.read()

    if not success:
        break


    # Mirror image
    frame = cv2.flip(frame, 1)


    # Convert colour space
    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    # Detect hand
    results = hands.process(rgb)


    if results.multi_hand_landmarks:

        for hand in results.multi_hand_landmarks:


            # Draw hand
            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )


            # Index fingertip
            fingertip = hand.landmark[8]


            # Normalised coordinates
            x = fingertip.x
            y = fingertip.y


            # Convert to screen coordinates

            screen_x = int(
                x * screen_width
            )

            screen_y = int(
                y * screen_height
            )


            pyautogui.moveTo(
                screen_x,
                screen_y
            )


    cv2.imshow(
        "Camera Mouse",
        frame
    )


    # Quit with Q
    if cv2.waitKey(1) & 0xff == ord("q"):
        break


camera.release()
cv2.destroyAllWindows()