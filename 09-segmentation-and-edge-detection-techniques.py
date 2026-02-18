import cv2
import numpy as np
from config import get_img_path

img = cv2.imread(get_img_path())
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Original", img)
cv2.waitKey(0)

# Sobel
sobelX = cv2.Sobel(img, cv2.CV_64F, 1, 0)
sobelY = cv2.Sobel(img, cv2.CV_64F, 0, 1)

sobelX = np.uint8(np.absolute(sobelX))
sobelY = np.uint8(np.absolute(sobelY))

sobel = cv2.bitwise_or(sobelX, sobelY)

cv2.imshow("Sobel", sobel)
cv2.waitKey(0)

# Scharr
scharrX = cv2.Scharr(img, cv2.CV_64F, 1, 0)
scharrY = cv2.Scharr(img, cv2.CV_64F, 0, 1)

scharrX = np.uint8(np.absolute(scharrX))
scharrY = np.uint8(np.absolute(scharrY))

scharr = cv2.bitwise_or(scharrX, scharrY)

cv2.imshow("Scharr", scharr)
cv2.waitKey(0)

# Laplacian
lap = cv2.Laplacian(img, cv2.CV_64F)
lap = np.uint8(np.absolute(lap))

cv2.imshow("Laplacian", lap)
cv2.waitKey(0)

cv2.destroyAllWindows()

# Canny Edge Detector
gaussianBlurredImg = cv2.GaussianBlur(img, (3, 3), 0)
canny1 = cv2.Canny(gaussianBlurredImg , 10, 50)

bilateralBlurredImg = cv2.bilateralFilter(img, 9, 75, 75)
canny2 = cv2.Canny(bilateralBlurredImg, 50, 150)

output = np.vstack([np.hstack([gaussianBlurredImg , bilateralBlurredImg]), np.hstack([canny1, canny2])])

cv2.imshow("Canny Edge Detection", output)
cv2.waitKey(0)
