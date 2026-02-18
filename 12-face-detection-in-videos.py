import cv2
import numpy as np
from config import get_video_path, get_xml_path

video = cv2.VideoCapture(get_video_path())

while True:
    ret, frame = video.read()

    if not ret:
        print("Error! Can't open video!")
        break

    newWidth = 600
    newSize = (newWidth, int(frame.shape[0] / frame.shape[1] * newWidth))

    frame = cv2.resize(frame, newSize, interpolation = cv2.INTER_AREA)

    grayImg = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faceDetector = cv2.CascadeClassifier(get_xml_path('haarcascade_frontalface_alt.xml'))

    faces = faceDetector.detectMultiScale(grayImg, 1.1, 3, minSize = (1, 1))

    tempFrame = frame.copy()
    for (x, y, w, h) in faces:
        cv2.rectangle(tempFrame, (x, y), (x + w, y + h), (255, 0, 0), 7)

    cv2.imshow(str(len(faces)) + " face(s) detected", tempFrame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()
