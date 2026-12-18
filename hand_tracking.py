import cv2
import mediapipe as mp


class HandDetector:

    def __init__(self):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mp_draw = mp.solutions.drawing_utils

    def find_hands(self, image):

        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(image_rgb)

        if self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                self.mp_draw.draw_landmarks(
                    image,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )

        return image

    def find_position(self, image):

        landmark_list = []

        if self.results.multi_hand_landmarks:

            for hand in self.results.multi_hand_landmarks:

                for id, landmark in enumerate(hand.landmark):

                    height, width, channels = image.shape

                    cx = int(landmark.x * width)
                    cy = int(landmark.y * height)

                    landmark_list.append([id, cx, cy])

        return landmark_list