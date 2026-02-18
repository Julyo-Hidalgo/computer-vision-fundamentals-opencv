import cv2
import numpy
import mahotas
from config import get_img_path

img = cv2.imread(get_img_path())
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 

blurredImg = cv2.GaussianBlur(img, (7, 7), 0)

# Binary thresholding
(T, binThreshold) = cv2.threshold(blurredImg, 160, 255, cv2.THRESH_BINARY)
(T, binIThreshold) = cv2.threshold(blurredImg, 160, 255, cv2.THRESH_BINARY_INV)

cv2.imshow("Binary thresholding", binThreshold)
cv2.waitKey(0)
cv2.imshow("Binary inverted thresholding", binIThreshold)
cv2.waitKey(0)

cv2.destroyAllWindows()

# Adaptative thresholding
adapMeanThreshold = cv2.adaptiveThreshold(blurredImg, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 21, 5)
adapGaussThreshold = cv2.adaptiveThreshold(blurredImg, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 5)

adapThreshold = numpy.vstack([
        numpy.hstack([img, blurredImg]),
        numpy.hstack([adapMeanThreshold, adapGaussThreshold])
    ])

cv2.imshow("Adaptative thresholding", adapThreshold)
cv2.waitKey(0)

cv2.destroyAllWindows()

# Otsu and Riddler-Calvard thresholding
T = mahotas.thresholding.otsu(blurredImg) # or mahotas.otsu(p)
OtsuThreshold = img.copy()
OtsuThreshold[OtsuThreshold > T] = 255 
OtsuThreshold[OtsuThreshold < T] = 0
OtsuThreshold = cv2.bitwise_not(OtsuThreshold)

T = mahotas.thresholding.rc(blurredImg) # or mahotas.rc(p)
RCThreshold = img.copy()
RCThreshold[RCThreshold > T] = 255 
RCThreshold[RCThreshold < T] = 0
RCThreshold = cv2.bitwise_not(RCThreshold)

ORCThreshold = numpy.vstack([
        numpy.hstack([img, blurredImg]),
        numpy.hstack([OtsuThreshold, RCThreshold ])
    ])

cv2.imshow("Otsu and Riddler-Calvard thresholding", ORCThreshold)
cv2.waitKey(0)
