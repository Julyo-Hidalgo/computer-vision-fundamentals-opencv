import cv2
import numpy
from matplotlib import pyplot
from config import get_img_path

img = cv2.imread(get_img_path())

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#cv2.imshow("Gray scale image", gray)
#cv2.waitKey(0)
#
#pyplot.figure()
#pyplot.title("B&W histogram")
#pyplot.xlabel("Intensity")
#pyplot.ylabel("Pixels qty")
#pyplot.xlim([0, 256])
#histogram = cv2.calcHist([gray], [0], None, [256], [0, 256])
#pyplot.plot(histogram)
#
#pyplot.figure()
#pyplot.title("B&W histogram")
#pyplot.xlabel("Intensity")
#pyplot.ylabel("Pixels qty")
#pyplot.hist(gray.ravel(), 256, [0,256])
#pyplot.show(block=False)
#pyplot.waitforbuttonpress(0)
#pyplot.close('all')
#
#cv2.destroyAllWindows()
#
#cv2.imshow("Colorful img", img)
#channels = cv2.split(img)
#fig, ax = pyplot.subplots()
#ax.set_title("Colorful histogram")
#ax.set_xlabel("Intensity")
#ax.set_ylabel("Pixels qty")
#ax.set_xlim([0, 256])
#
#ax.plot(cv2.calcHist([channels[0]], [0], None, [256], [0, 256]), color="b")
#ax.plot(cv2.calcHist([channels[1]], [0], None, [256], [0, 256]), color="g")
#ax.plot(cv2.calcHist([channels[2]], [0], None, [256], [0, 256]), color="r")
#pyplot.show()

#pyplot.close('all')
#cv2.destroyAllWindows()

cv2.imshow("Original histogram image", gray)
cv2.waitKey(0)
fig, (ax1, ax2) = pyplot.subplots(2, 1)
ax1.set_title("Original histogram")
ax1.hist(gray.ravel(), 256, [0, 256])
equalizedHist = cv2.equalizeHist(gray)
cv2.imshow("Equalized histogram image", equalizedHist)
cv2.waitKey(0)
ax2.hist(equalizedHist.ravel(), 256, [0, 256])
ax2.set_title("Equalized histogram")
pyplot.show()
