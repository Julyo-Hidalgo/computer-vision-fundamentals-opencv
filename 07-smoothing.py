import cv2
import numpy
from config import get_img_path

img = cv2.imread(get_img_path())

# Resize image
img = img[::2, ::2] 

# Mean smoothing
meanSmoothing = numpy.vstack([ numpy.hstack([img, cv2.blur(img, (3, 3))]),
                                numpy.hstack([cv2.blur(img, (5, 5)), cv2.blur(img, (7, 7))]),
                                numpy.hstack([cv2.blur(img, (9, 9)), cv2.blur(img, (11, 11))]),
                                ])
cv2.imshow("Mean smoothing", meanSmoothing )
cv2.waitKey(0)


# Gaussian smoothing
gaussianSmoothing = numpy.vstack([ numpy.hstack([img, cv2.GaussianBlur(img, (3, 3), 0)]),
                                numpy.hstack([cv2.GaussianBlur(img, (5, 5), 0), cv2.GaussianBlur(img, (7, 7), 0)]),
                                numpy.hstack([cv2.GaussianBlur(img, (9, 9), 0), cv2.GaussianBlur(img, (11, 11), 0)]),
                                ])
cv2.imshow("Gaussian smoothing", gaussianSmoothing )
cv2.waitKey(0)

# Median smoothing
medianSmoothing = numpy.vstack([ numpy.hstack([img, cv2.medianBlur(img, 3)]),
                                numpy.hstack([cv2.medianBlur(img, 5), cv2.medianBlur(img, 7)]),
                                numpy.hstack([cv2.medianBlur(img, 9), cv2.medianBlur(img, 11)]),
                                ])
cv2.imshow("Median smoothing", medianSmoothing )
cv2.waitKey(0)

# Bilateral smoothing
bilateralSmoothing = numpy.vstack([ numpy.hstack([img, cv2.bilateralFilter(img, 3, 21, 21)]),
                                numpy.hstack([cv2.bilateralFilter(img, 5, 35, 35), cv2.bilateralFilter(img, 7, 49, 49)]),
                                numpy.hstack([cv2.bilateralFilter(img, 9, 63, 63), cv2.bilateralFilter(img, 11, 77, 77)]),
                                ])
cv2.imshow("Bilateral smoothing", bilateralSmoothing )
cv2.waitKey(0)

