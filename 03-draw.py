import cv2
from config import get_img_path

img = cv2.imread(get_img_path())

blue = ( 255, 0, 0)
green = (0, 255, 0)
red = (0, 0, 255)

img[50:70, :] = green

cv2.rectangle(img, (150, 150), (200, 400), blue, 2, cv2.LINE_4, 1)

(x, y) = (img.shape[1] // 2, img.shape[0] // 2)
radius = 15
cv2.circle(img, (x, y), radius, red, 2)

cv2.line(img, (1, 1), (150, 150), blue, 3)

font = cv2.FONT_HERSHEY_SCRIPT_SIMPLEX; # Look for the font enumerations: https://docs.opencv.org/3.4/d0/de1/group__core.html
cv2.putText(img, 'This is a text', (30, 500), font, 2, blue, 5)

cv2.imshow("Draws", img)

cv2.waitKey(0)
