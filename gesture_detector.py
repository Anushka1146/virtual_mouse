# ==========================================
# gesture_detector.py
# Purpose:
# Detect hand gestures using landmark data.
# ==========================================

import math


class GestureDetector:

    def __init__(self):

        # Distance threshold for finger-touch gestures
        self.touch_threshold = 35

    # --------------------------------------
    # Calculate distance between two points
    # --------------------------------------
    def calculate_distance(self, point_1, point_2):

        """
        Example:

        point_1 = (100, 100)
        point_2 = (150, 100)

        distance = 50
        """

        x1, y1 = point_1
        x2, y2 = point_2

        distance = math.hypot(
            x2 - x1,
            y2 - y1
        )

        return distance

    # --------------------------------------
    # Get landmark position
    # --------------------------------------
    def get_point(self, landmarks, landmark_id):

        for point in landmarks:

            if point[0] == landmark_id:
                return (point[1], point[2])

        return None

    # --------------------------------------
    # Check if finger is up
    # --------------------------------------
    def is_finger_up(
        self,
        landmarks,
        tip_id,
        lower_joint_id
    ):

        tip = self.get_point(
            landmarks,
            tip_id
        )

        lower_joint = self.get_point(
            landmarks,
            lower_joint_id
        )

        if tip is None or lower_joint is None:
            return False

        # Smaller Y means higher on screen
        return tip[1] < lower_joint[1]

    # --------------------------------------
    # Detect all finger states
    # --------------------------------------
    def get_finger_states(self, landmarks):

        """
        Returns:

        {
            "thumb": True,
            "index": True,
            "middle": False,
            "ring": False,
            "little": False
        }
        """

        if not landmarks:
            return None

        finger_states = {

            "thumb":
                self.get_point(
                    landmarks,
                    4
                )[0]
                >
                self.get_point(
                    landmarks,
                    3
                )[0],

            "index":
                self.is_finger_up(
                    landmarks,
                    8,
                    6
                ),

            "middle":
                self.is_finger_up(
                    landmarks,
                    12,
                    10
                ),

            "ring":
                self.is_finger_up(
                    landmarks,
                    16,
                    14
                ),

            "little":
                self.is_finger_up(
                    landmarks,
                    20,
                    18
                )
        }

        return finger_states

    # --------------------------------------
    # Open Palm Gesture
    # --------------------------------------
    def is_open_palm(self, landmarks):

        fingers = self.get_finger_states(
            landmarks
        )

        if not fingers:
            return False

        return all(fingers.values())

    # --------------------------------------
    # Cursor Movement Mode
    # Only Index Finger Up
    # --------------------------------------
    def is_cursor_mode(self, landmarks):

        fingers = self.get_finger_states(
            landmarks
        )

        if not fingers:
            return False

        return (
            fingers["index"]
            and not fingers["middle"]
            and not fingers["ring"]
            and not fingers["little"]
        )

    # --------------------------------------
    # Scroll Mode
    # Index + Middle Up
    # --------------------------------------
    def is_scroll_mode(self, landmarks):

        fingers = self.get_finger_states(
            landmarks
        )

        if not fingers:
            return False

        return (
            fingers["index"]
            and fingers["middle"]
            and not fingers["ring"]
            and not fingers["little"]
        )

    # --------------------------------------
    # Zoom Mode
    # Index + Middle + Ring Up
    # --------------------------------------
    def is_zoom_mode(self, landmarks):

        fingers = self.get_finger_states(
            landmarks
        )

        if not fingers:
            return False

        return (
            fingers["index"]
            and fingers["middle"]
            and fingers["ring"]
        )

    # --------------------------------------
    # Left Click
    # Thumb touches Index Finger
    # --------------------------------------
    def is_left_click(self, landmarks):

        thumb_tip = self.get_point(
            landmarks,
            4
        )

        index_tip = self.get_point(
            landmarks,
            8
        )

        if thumb_tip is None or index_tip is None:
            return False

        distance = self.calculate_distance(
            thumb_tip,
            index_tip
        )

        return distance < self.touch_threshold

    # --------------------------------------
    # Right Click
    # Thumb touches Middle Finger
    # --------------------------------------
    def is_right_click(self, landmarks):

        thumb_tip = self.get_point(
            landmarks,
            4
        )

        middle_tip = self.get_point(
            landmarks,
            12
        )

        if thumb_tip is None or middle_tip is None:
            return False

        distance = self.calculate_distance(
            thumb_tip,
            middle_tip
        )

        return distance < self.touch_threshold