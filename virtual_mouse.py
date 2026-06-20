# ==========================================
# virtual_mouse.py
# Purpose:
# Main file that connects:
#
# HandTracker
# GestureDetector
# MouseController
#
# ==========================================

import cv2
import time

from hand_tracker import HandTracker
from gesture_detector import GestureDetector
from mouse_controller import MouseController


# --------------------------------------
# Create Objects
# --------------------------------------

hand_tracker = HandTracker()

gesture_detector = GestureDetector()

mouse_controller = MouseController()


# --------------------------------------
# Open Webcam
# --------------------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("Unable to open webcam")
    exit()


# --------------------------------------
# Mouse Activation Variables
# --------------------------------------

mouse_is_active = False

last_toggle_time = 0

toggle_cooldown = 1.0


# --------------------------------------
# Variables for Scroll / Zoom
# --------------------------------------

previous_hand_y = None


# --------------------------------------
# Main Loop
# --------------------------------------

while True:

    success, frame = camera.read()

    if not success:
        break

    # Mirror image for natural movement
    frame = cv2.flip(frame, 1)

    # Detect hand landmarks
    frame, landmarks = hand_tracker.find_hand_landmarks(
        frame,
        draw_landmarks=True
    )

    # ----------------------------------
    # If Hand Found
    # ----------------------------------

    if landmarks:

        current_time = time.time()

        # ------------------------------
        # Open Palm = Start / Stop
        # ------------------------------

        if gesture_detector.is_open_palm(landmarks):

            if (
                current_time - last_toggle_time
                > toggle_cooldown
            ):

                mouse_is_active = not mouse_is_active

                last_toggle_time = current_time

                print(
                    "Virtual Mouse:",
                    "ON" if mouse_is_active else "OFF"
                )

        # ------------------------------
        # Only work when active
        # ------------------------------

        if mouse_is_active:

            # --------------------------
            # Get Index Finger Position
            # --------------------------

            index_finger_position = (
                hand_tracker.get_landmark_position(
                    landmarks,
                    8
                )
            )

            if index_finger_position:

                index_x, index_y = (
                    index_finger_position
                )

                frame_height, frame_width, _ = (
                    frame.shape
                )

                # ----------------------
                # Convert Camera Space
                # to Screen Space
                # ----------------------

                screen_x = int(
                    index_x
                    * mouse_controller.screen_width
                    / frame_width
                )

                screen_y = int(
                    index_y
                    * mouse_controller.screen_height
                    / frame_height
                )

                # ----------------------
                # Cursor Movement
                # ----------------------

                if gesture_detector.is_cursor_mode(
                    landmarks
                ):

                    mouse_controller.move_cursor(
                        screen_x,
                        screen_y
                    )

                # ----------------------
                # Left Click
                # ----------------------

                if gesture_detector.is_left_click(
                    landmarks
                ):

                    mouse_controller.left_click()

                # ----------------------
                # Right Click
                # ----------------------

                if gesture_detector.is_right_click(
                    landmarks
                ):

                    mouse_controller.right_click()

                # ----------------------
                # Scroll Mode
                # ----------------------

                if gesture_detector.is_scroll_mode(
                    landmarks
                ):

                    if previous_hand_y is not None:

                        movement = (
                            previous_hand_y
                            - index_y
                        )

                        if movement > 20:

                            mouse_controller.scroll_up()

                        elif movement < -20:

                            mouse_controller.scroll_down()

                    previous_hand_y = index_y

                else:

                    previous_hand_y = None

                # ----------------------
                # Zoom Mode
                # ----------------------

                if gesture_detector.is_zoom_mode(
                    landmarks
                ):

                    if previous_hand_y is not None:

                        movement = (
                            previous_hand_y
                            - index_y
                        )

                        if movement > 20:

                            mouse_controller.zoom_in()

                        elif movement < -20:

                            mouse_controller.zoom_out()

                    previous_hand_y = index_y

    # ----------------------------------
    # Display Status
    # ----------------------------------

    status_text = (
        "Mouse ON"
        if mouse_is_active
        else "Mouse OFF"
    )

    cv2.putText(
        frame,
        status_text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # ----------------------------------
    # Show Camera Window
    # ----------------------------------

    cv2.imshow(
        "Virtual Mouse",
        frame
    )

    # ----------------------------------
    # Press Q to Exit
    # ----------------------------------

    key = cv2.waitKey(1)

    if key == ord('q'):
        break


# --------------------------------------
# Cleanup
# --------------------------------------

camera.release()

cv2.destroyAllWindows()