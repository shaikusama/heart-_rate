import cv2

class FaceDetector:

    def __init__(self):

        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_eye.xml"
        )

    def detect_eyes(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5
        )

        eyes_list = []

        for (x, y, w, h) in faces:

            roi_gray = gray[y:y+h, x:x+w]

            eyes = self.eye_cascade.detectMultiScale(
                roi_gray,
                scaleFactor=1.1,
                minNeighbors=5
            )

            for (ex, ey, ew, eh) in eyes:

                eyes_list.append(
                    (
                        x + ex,
                        y + ey,
                        ew,
                        eh
                    )
                )

        return eyes_list