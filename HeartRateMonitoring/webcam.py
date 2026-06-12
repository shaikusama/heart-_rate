import cv2

class Webcam:
    def __init__(self):
        self.cap = None

    def start(self):
        self.cap = cv2.VideoCapture(0)

    def get_frame(self):
        if self.cap is None:
            return None

        ret, frame = self.cap.read()

        if ret:
            return frame

        return None

    def stop(self):
        if self.cap:
            self.cap.release()
            cv2.destroyAllWindows()