import cv2
from src.realtime.camera import Camera

camera= Camera()
while True:
    frame = camera.read()
    if frame is None:
        break

    cv2.imshow("AI Sign Language Translator",frame)
    key = cv2.waitKey(1)
    if key == ord("q"):
        break

camera.release()