import cv2
import mediapipe as mp

class DrowningDetection:

    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose()

    def detect_movement(self, frame):

        rgb_frame = cv2.cvtColor(
            frame, cv2.COLOR_BGR2RGB
        )

        results = self.pose.process(rgb_frame)

        if results.pose_landmarks:
            return "Person Detected"

        return "No Person Detected"
