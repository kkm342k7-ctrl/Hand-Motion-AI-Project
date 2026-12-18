import pyautogui
import time


class PresentationControl:

    def __init__(self):

        self.previous_x = None

        self.swipe_threshold = 120

        self.last_action_time = 0

        self.cooldown = 1.0

        self.previous_gesture = "NONE"

    def can_perform_action(self):

        current_time = time.time()

        if current_time - self.last_action_time > self.cooldown:

            self.last_action_time = current_time

            return True

        return False

    def control_presentation(self, gesture, landmarks):

        current_time = time.time()

        action = "WAITING"

        # START PRESENTATION
        if gesture == "THUMBS UP":

            if self.previous_gesture != "THUMBS UP":

                if self.can_perform_action():

                    pyautogui.press("f5")

                    action = "START PRESENTATION"

        # BLACK SCREEN / PAUSE
        elif gesture == "OPEN PALM":

            if self.previous_gesture != "OPEN PALM":

                if self.can_perform_action():

                    pyautogui.press("b")

                    action = "PAUSE / RESUME"

        # SWIPE DETECTION
        elif gesture == "TWO FINGERS":

            wrist_x = landmarks[0][1]

            if self.previous_x is not None:

                difference = wrist_x - self.previous_x

                if abs(difference) > self.swipe_threshold:

                    if self.can_perform_action():

                        if difference > 0:

                            pyautogui.press("right")

                            action = "NEXT SLIDE"

                        else:

                            pyautogui.press("left")

                            action = "PREVIOUS SLIDE"

                        self.previous_x = wrist_x

            else:

                self.previous_x = wrist_x

        else:

            self.previous_x = None

        self.previous_gesture = gesture

        return action

    def reset(self):

        self.previous_x = None

        self.previous_gesture = "NONE"