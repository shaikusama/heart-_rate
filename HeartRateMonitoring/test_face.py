from webcam import Webcam
from face_detection import FaceDetector
import cv2

cam = Webcam()
detector = FaceDetector()

cam.start()

while True:
    frame = cam.get_frame()

    if frame is None:
        continue

    faces = detector.detect_face(frame)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("Face Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.stop()