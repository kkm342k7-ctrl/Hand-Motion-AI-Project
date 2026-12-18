import math


class GestureRecognition:

    def __init__(self):
        self.gesture = "No Gesture"

    def calculate_distance(self, point1, point2):

        x1, y1 = point1[1], point1[2]
        x2, y2 = point2[1], point2[2]

        distance = math.sqrt(
            (x2 - x1) ** 2 +
            (y2 - y1) ** 2
        )

        return distance

    def recognize_gesture(self, landmarks):

        if len(landmarks) < 21:
            return "No Hand", 0

        # Finger positions
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]

        index_tip = landmarks[8]
        index_pip = landmarks[6]

        middle_tip = landmarks[12]
        middle_pip = landmarks[10]

        ring_tip = landmarks[16]
        ring_pip = landmarks[14]

        pinky_tip = landmarks[20]
        pinky_pip = landmarks[18]

        # Determine extended fingers
        thumb_extended = (
            self.calculate_distance(thumb_tip, landmarks[5])
            >
            self.calculate_distance(thumb_ip, landmarks[5]) * 1.2
        )

        index_extended = index_tip[2] < index_pip[2]
        middle_extended = middle_tip[2] < middle_pip[2]
        ring_extended = ring_tip[2] < ring_pip[2]
        pinky_extended = pinky_tip[2] < pinky_pip[2]

        fingers = [
            thumb_extended,
            index_extended,
            middle_extended,
            ring_extended,
            pinky_extended
        ]

        finger_count = sum(fingers)

        # Pinch detection
        pinch_distance = self.calculate_distance(
            thumb_tip,
            index_tip
        )

        if pinch_distance < 35:
            self.gesture = "PINCH"

        elif thumb_extended and finger_count == 1:
            self.gesture = "THUMBS UP"

        elif finger_count == 5:
            self.gesture = "OPEN PALM"

        elif finger_count == 0:
            self.gesture = "CLOSED FIST"

        elif fingers == [False, True, False, False, False]:
            self.gesture = "ONE FINGER"

        elif fingers == [False, True, True, False, False]:
            self.gesture = "TWO FINGERS"

        elif fingers == [False, True, True, True, False]:
            self.gesture = "THREE FINGERS"

        else:
            self.gesture = "UNKNOWN GESTURE"

        return self.gesture, finger_count