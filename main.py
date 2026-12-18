import cv2

from hand_tracking import HandDetector
from gesture_recognition import GestureRecognition
from air_mouse import AirMouse
from volume_control import VolumeControl
from presentation_control import PresentationControl


# =====================================
# INITIALIZE WEBCAM
# =====================================

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


# =====================================
# INITIALIZE MODULES
# =====================================

detector = HandDetector()

gesture_detector = GestureRecognition()

air_mouse = AirMouse()

volume_control = VolumeControl()

presentation = PresentationControl()


# =====================================
# CONTROL SETTINGS
# =====================================

air_mouse_enabled = False

volume_enabled = False

presentation_enabled = False


print("================================")
print("       HAND MOTION AI")
print("================================")

print("M = Toggle Air Mouse")

print("V = Toggle Volume Control")

print("P = Toggle Presentation Control")

print("Q = Exit Application")


# =====================================
# MAIN PROGRAM LOOP
# =====================================

try:

    while True:

        success, image = camera.read()

        if not success:

            print("Camera not detected!")

            break

        image = cv2.flip(image, 1)

        frame_height, frame_width, _ = image.shape


        # =====================================
        # HAND DETECTION
        # =====================================

        image = detector.find_hands(image)

        landmark_list = detector.find_position(image)


        gesture = "NO HAND"

        finger_count = 0

        action = "WAITING"

        volume_level = volume_control.get_volume()


        # =====================================
        # GESTURE RECOGNITION
        # =====================================

        if landmark_list:

            first_hand = landmark_list[:21]

            gesture, finger_count = (
                gesture_detector.recognize_gesture(first_hand)
            )


            # =====================================
            # PRESENTATION CONTROL
            # =====================================

            if presentation_enabled:

                action = presentation.control_presentation(
                    gesture,
                    first_hand
                )

                air_mouse.stop()


            # =====================================
            # VOLUME CONTROL
            # =====================================

            elif volume_enabled:

                wrist_y = first_hand[0][2]

                volume_level = volume_control.set_volume(
                    wrist_y,
                    frame_height
                )

                action = "VOLUME CONTROL"

                air_mouse.stop()


            # =====================================
            # AIR MOUSE
            # =====================================

            elif air_mouse_enabled:

                action = air_mouse.control_mouse(
                    first_hand,
                    frame_width,
                    frame_height
                )


            else:

                action = "WAITING"


        else:

            air_mouse.stop()

            presentation.reset()


        # =====================================
        # DISPLAY PROJECT TITLE
        # =====================================

        cv2.putText(
            image,
            "HAND MOTION AI",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )


        # =====================================
        # DISPLAY GESTURE
        # =====================================

        cv2.putText(
            image,
            "GESTURE: " + gesture,
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )


        # =====================================
        # DISPLAY FINGER COUNT
        # =====================================

        cv2.putText(
            image,
            "FINGERS: " + str(finger_count),
            (20, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )


        # =====================================
        # AIR MOUSE STATUS
        # =====================================

        mouse_status = "ON" if air_mouse_enabled else "OFF"

        cv2.putText(
            image,
            "AIR MOUSE: " + mouse_status,
            (20, 175),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 100, 255),
            2
        )


        # =====================================
        # VOLUME CONTROL STATUS
        # =====================================

        volume_status = "ON" if volume_enabled else "OFF"

        cv2.putText(
            image,
            "VOLUME CONTROL: " + volume_status,
            (20, 220),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )


        # =====================================
        # DISPLAY VOLUME
        # =====================================

        cv2.putText(
            image,
            "VOLUME: " + str(volume_level) + "%",
            (20, 265),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )


        # =====================================
        # PRESENTATION STATUS
        # =====================================

        presentation_status = (
            "ON" if presentation_enabled else "OFF"
        )

        cv2.putText(
            image,
            "PRESENTATION: " + presentation_status,
            (20, 310),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (255, 200, 0),
            2
        )


        # =====================================
        # CURRENT ACTION
        # =====================================

        cv2.putText(
            image,
            "ACTION: " + action,
            (20, 355),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (0, 255, 0),
            2
        )


        # =====================================
        # KEYBOARD INSTRUCTIONS
        # =====================================

        cv2.putText(
            image,
            "M: MOUSE | V: VOLUME | P: PRESENTATION | Q: EXIT",
            (10, frame_height - 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.42,
            (255, 255, 255),
            1
        )


        # =====================================
        # DISPLAY CAMERA
        # =====================================

        cv2.imshow("HAND MOTION AI", image)

        key = cv2.waitKey(1) & 0xFF


        # =====================================
        # TOGGLE AIR MOUSE
        # =====================================

        if key == ord('m'):

            air_mouse_enabled = not air_mouse_enabled

            if air_mouse_enabled:

                volume_enabled = False

                presentation_enabled = False

            else:

                air_mouse.stop()

            presentation.reset()

            print("AIR MOUSE:", air_mouse_enabled)


        # =====================================
        # TOGGLE VOLUME CONTROL
        # =====================================

        if key == ord('v'):

            volume_enabled = not volume_enabled

            if volume_enabled:

                air_mouse_enabled = False

                presentation_enabled = False

                air_mouse.stop()

            print("VOLUME CONTROL:", volume_enabled)

            presentation.reset()


        # =====================================
        # TOGGLE PRESENTATION CONTROL
        # =====================================

        if key == ord('p'):

            presentation_enabled = not presentation_enabled

            if presentation_enabled:

                air_mouse_enabled = False

                volume_enabled = False

                air_mouse.stop()

            presentation.reset()

            print(
                "PRESENTATION CONTROL:",
                presentation_enabled
            )


        # =====================================
        # EXIT APPLICATION
        # =====================================

        if key == ord('q'):

            break


# =====================================
# CLEANUP
# =====================================

finally:

    air_mouse.stop()

    camera.release()

    cv2.destroyAllWindows()

    print("HAND MOTION AI STOPPED")