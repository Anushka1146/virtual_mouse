# ==========================================
# hand_tracker.py
# Purpose:
# Detect a hand using MediaPipe and return
# the coordinates of all 21 landmarks.
# ==========================================

import cv2
import mediapipe as mp


class HandTracker:

    def __init__(
        self,
        max_hands=1,
        detection_confidence=0.7,
        tracking_confidence=0.7
    ):
        """
        Constructor

        Runs automatically when:
        tracker = HandTracker()

        This initializes the MediaPipe hand model.
        """

        # Store MediaPipe hand module
        self.mp_hands = mp.solutions.hands

        # Create hand detector object
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

        # Utility used to draw landmarks
        self.mp_draw = mp.solutions.drawing_utils

    # --------------------------------------
    # Detect hand landmarks
    # --------------------------------------
    def find_hand_landmarks(self, frame, draw_landmarks=True):

        """
        Input:
            frame -> webcam image

        Output:
            frame -> image with drawings
            landmarks -> list of landmark points

        Example landmark:

            [8, 300, 200]

            8   = index finger tip
            300 = x coordinate
            200 = y coordinate
        """

        landmarks = []

        # Convert BGR image to RGB
        # MediaPipe works with RGB
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Process frame
        results = self.hands.process(rgb_frame)

        # Check if a hand is detected
        if results.multi_hand_landmarks:

            # Only process first hand
            hand = results.multi_hand_landmarks[0]

            frame_height, frame_width, _ = frame.shape

            # Loop through all 21 points
            for landmark_id, landmark in enumerate(hand.landmark):

                # Convert normalized coordinates
                # into pixel coordinates
                x_position = int(
                    landmark.x * frame_width
                )

                y_position = int(
                    landmark.y * frame_height
                )

                landmarks.append(
                    [
                        landmark_id,
                        x_position,
                        y_position
                    ]
                )

            # Draw landmarks on frame
            if draw_landmarks:

                self.mp_draw.draw_landmarks(
                    frame,
                    hand,
                    self.mp_hands.HAND_CONNECTIONS
                )

        return frame, landmarks

    # --------------------------------------
    # Get one specific landmark
    # --------------------------------------
    def get_landmark_position(
        self,
        landmarks,
        landmark_id
    ):
        """
        Example:

        get_landmark_position(
            landmarks,
            8
        )

        returns:

        (300, 200)
        """

        for point in landmarks:

            if point[0] == landmark_id:
                return point[1], point[2]

        return None