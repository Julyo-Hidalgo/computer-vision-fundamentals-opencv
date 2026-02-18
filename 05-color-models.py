import cv2
import numpy
from config import get_img_path

img = cv2.imread(get_img_path())
cv2.imshow("RGB", img)
cv2.waitKey(0)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray", gray)
cv2.waitKey(0)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow("HSV", hsv)
cv2.waitKey(0)

lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
cv2.imshow("L*a*b", lab)
cv2.waitKey(0)

cv2.destroyAllWindows()

(blue, red, green) = cv2.split(img)
zeros = numpy.zeros(img.shape[:2], dtype="uint8")

cv2.imshow("Red channel", cv2.merge([zeros, zeros, red]))
cv2.waitKey(0)

cv2.imshow("Green channel", cv2.merge([zeros, green, zeros]))
cv2.waitKey(0)

cv2.imshow("Blue channel", cv2.merge([blue, zeros, zeros]))
cv2.waitKey(0)
