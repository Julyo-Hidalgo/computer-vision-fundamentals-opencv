import cv2
import numpy as np
from config import get_img_path, get_xml_path

img = cv2.imread(get_img_path('people.jpg'))

cv2.imshow("People", img)
cv2.waitKey(0)

grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faceDetector = cv2.CascadeClassifier(get_xml_path('haarcascade_frontalface_alt.xml'))

faces = faceDetector.detectMultiScale(grayImg, 1.1, 3, minSize = (1, 1))

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 7)

cv2.imshow(str(len(faces)) + " face(s) detected", img)
cv2.waitKey(0)
