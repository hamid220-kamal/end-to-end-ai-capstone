import cv2
import os
import numpy as np

class FaceAuth:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.authorized_users = ["Admin"] # Simple list for now, can be expanded to a DB

    def detect_face(self, frame):
        """Detects faces in a frame and returns bounding boxes."""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
        return faces

    def verify_user(self, frame):
        """
        Simulated verification. In a real scenario, this would compare embeddings.
        For this capstone, if a face is detected, we assume it's the Admin.
        Returns: (is_authenticated, user_name)
        """
        faces = self.detect_face(frame)
        if len(faces) > 0:
            return True, "Admin"
        return False, None
