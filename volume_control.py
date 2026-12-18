
import pyautogui
from pycaw.pycaw import AudioUtilities


class VolumeControl:

    def __init__(self):

        # Connect to Windows audio device
        devices = AudioUtilities.GetSpeakers()

        # Access the volume interface
        self.volume = devices.EndpointVolume

        self.current_volume = self.get_volume()

    def get_volume(self):

        # Get current system volume
        volume = self.volume.GetMasterVolumeLevelScalar()

        return int(volume * 100)

    def set_volume(self, hand_y, frame_height):

        # Define hand movement range
        min_y = 80
        max_y = frame_height - 80

        hand_y = max(min_y, min(hand_y, max_y))

        # Convert hand position into volume
        volume = 1 - (
            (hand_y - min_y) / (max_y - min_y)
        )

        # Change actual Windows volume
        self.volume.SetMasterVolumeLevelScalar(
            float(volume),
            None
        )

        self.current_volume = int(volume * 100)

        return self.current_volume
