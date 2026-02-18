import cv2
import numpy as np
from config import get_video_path, get_xml_path

video = cv2.VideoCapture(get_video_path())

while True:
    ret, frame = video.read()

    if not ret:
        print("Error! Can't open video!")
        break

    darkGreenColor = (60, 120, 0)
    lightGreenColor = (140, 255, 80)

    obj = cv2.inRange(frame, darkGreenColor, lightGreenColor )
    obj = cv2.GaussianBlur(obj, (7, 7), 0)

    (cnts, lx) = cv2.findContours(obj.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if len(cnts) > 0:
        cnt = sorted(cnts, key = cv2.contourArea, reverse = True)[0]
        rect = np.int32(cv2.boxPoints(cv2.minAreaRect(cnt)))
        cv2.drawContours(frame, [rect], -1, (0, 255, 255),2)

    cv2.imshow("Tracking", frame)
    cv2.imshow("Binary", obj)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()
