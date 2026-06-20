# ==========================================
# mouse_controller.py
# Purpose:
# Control the mouse using PyAutoGUI.
# ==========================================

import pyautogui
import time


class MouseController:

    def __init__(self):

        # Get monitor resolution
        self.screen_width, self.screen_height = pyautogui.size()

        # Store previous cursor position
        self.previous_x = 0
        self.previous_y = 0

        # Cursor smoothing factor
        self.smoothing_factor = 5

        # Prevent multiple clicks from firing rapidly
        self.click_cooldown = 0.5

        # Store last click time
        self.last_click_time = 0

        # Safety feature:
        # Moving mouse to screen corner stops PyAutoGUI
        pyautogui.FAILSAFE = True

    # --------------------------------------
    # Smooth Cursor Movement
    # --------------------------------------
    def move_cursor(
        self,
        target_x,
        target_y
    ):

        """
        Smooth mouse movement.

        Instead of jumping directly,
        slowly move toward target.
        """

        smooth_x = self.previous_x + (
            target_x - self.previous_x
        ) / self.smoothing_factor

        smooth_y = self.previous_y + (
            target_y - self.previous_y
        ) / self.smoothing_factor

        pyautogui.moveTo(
            smooth_x,
            smooth_y
        )

        self.previous_x = smooth_x
        self.previous_y = smooth_y

    # --------------------------------------
    # Check Click Cooldown
    # --------------------------------------
    def can_click(self):

        current_time = time.time()

        if (
            current_time - self.last_click_time
            > self.click_cooldown
        ):
            self.last_click_time = current_time
            return True

        return False

    # --------------------------------------
    # Left Click
    # --------------------------------------
    def left_click(self):

        if self.can_click():

            pyautogui.click()

    # --------------------------------------
    # Right Click
    # --------------------------------------
    def right_click(self):

        if self.can_click():

            pyautogui.rightClick()

    # --------------------------------------
    # Scroll Up
    # --------------------------------------
    def scroll_up(self):

        pyautogui.scroll(120)

    # --------------------------------------
    # Scroll Down
    # --------------------------------------
    def scroll_down(self):

        pyautogui.scroll(-120)

    # --------------------------------------
    # Zoom In
    # CTRL + Mouse Wheel Up
    # --------------------------------------
    def zoom_in(self):

        pyautogui.keyDown("ctrl")

        pyautogui.scroll(120)

        pyautogui.keyUp("ctrl")

    # --------------------------------------
    # Zoom Out
    # CTRL + Mouse Wheel Down
    # --------------------------------------
    def zoom_out(self):

        pyautogui.keyDown("ctrl")

        pyautogui.scroll(-120)

        pyautogui.keyUp("ctrl")