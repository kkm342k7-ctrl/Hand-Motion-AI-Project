import pyautogui
import math
import time


class AirMouse:

    def __init__(self):

        self.screen_width, self.screen_height = pyautogui.size()

        self.previous_x = 0
        self.previous_y = 0

        self.smoothening = 5

        self.pinch_start_time = None
        self.mouse_down = False

        self.pinch_threshold = 0.35
        self.drag_delay = 0.25

        pyautogui.FAILSAFE = True

    def distance(self, point1, point2):

        x1, y1 = point1[1], point1[2]
        x2, y2 = point2[1], point2[2]

        return math.sqrt(
            (x2 - x1) ** 2 +
            (y2 - y1) ** 2
        )

    def control_mouse(self, landmarks, frame_width, frame_height):

        if len(landmarks) < 21:
            return "NO HAND"

        # Index finger tip
        index_tip = landmarks[8]

        # Thumb tip
        thumb_tip = landmarks[4]

        # Reference points for hand size
        wrist = landmarks[0]
        index_base = landmarks[5]

        # Map camera coordinates to screen coordinates
        camera_x = index_tip[1]
        camera_y = index_tip[2]

        target_x = int(
            (camera_x / frame_width) * self.screen_width
        )

        target_y = int(
            (camera_y / frame_height) * self.screen_height
        )

        # Keep cursor inside screen
        target_x = max(0, min(target_x, self.screen_width - 1))
        target_y = max(0, min(target_y, self.screen_height - 1))

        # Smooth cursor movement
        current_x = self.previous_x + (
            target_x - self.previous_x
        ) / self.smoothening

        current_y = self.previous_y + (
            target_y - self.previous_y
        ) / self.smoothening

        self.previous_x = current_x
        self.previous_y = current_y

        # Move actual computer cursor
        pyautogui.moveTo(
            int(current_x),
            int(current_y),
            duration=0
        )

        # Calculate pinch distance relative to hand size
        pinch_distance = self.distance(
            thumb_tip,
            index_tip
        )

        hand_size = self.distance(
            wrist,
            index_base
        )

        if hand_size == 0:
            return "HAND DETECTED"

        pinch_ratio = pinch_distance / hand_size

        # Detect pinch
        if pinch_ratio < self.pinch_threshold:

            if self.pinch_start_time is None:

                self.pinch_start_time = time.time()

            hold_time = time.time() - self.pinch_start_time

            # Start dragging after holding pinch
            if hold_time >= self.drag_delay:

                if not self.mouse_down:

                    pyautogui.mouseDown()
                    self.mouse_down = True

                return "DRAGGING"

            return "PINCH DETECTED"

        else:

            # Release mouse if dragging
            if self.mouse_down:

                pyautogui.mouseUp()
                self.mouse_down = False

            # Quick pinch becomes a left click
            elif self.pinch_start_time is not None:

                hold_time = time.time() - self.pinch_start_time

                if hold_time < self.drag_delay:

                    pyautogui.click()

            self.pinch_start_time = None

        return "MOUSE MOVING"

    def stop(self):

        if self.mouse_down:

            pyautogui.mouseUp()
            self.mouse_down = False

        self.pinch_start_time = None