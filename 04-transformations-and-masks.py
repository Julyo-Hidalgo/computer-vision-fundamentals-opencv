import cv2
import numpy
from config import get_img_path

img = cv2.imread(get_img_path())

## Crop
croppedImg = img[100:600, 100:300]

cv2.imshow("Crop", croppedImg)
cv2.waitKey(0)

## Resize 
width = img.shape[1]
height = img.shape[0]

aspectRatio = float(height / width)

newWidth = 400
newHeight = int(newWidth * aspectRatio)

newSize = (newWidth, newHeight)

resizedImg = cv2.resize(img, newSize, interpolation = cv2.INTER_AREA)
#resizedImg = img[::2, ::2]

cv2.imshow("Resize", resizedImg )
cv2.waitKey(0)

## Flip HV
flippedImg = img[::-1, ::-1]
#flippedImg = cv2.flip(img, -1)

cv2.imshow("Flip horizontal and vertical", flippedImg )
cv2.waitKey(0)

## Rotation (an affine transformation)
(h, w) = img.shape[0:2]
center = (w // 2, h // 2)

transformationMatrix = cv2.getRotationMatrix2D(center, 45, 1)

rotatedImg = cv2.warpAffine(img, transformationMatrix, (w, h))

cv2.imshow("Rotation", rotatedImg )
cv2.waitKey(0)

## Mask
mask = numpy.zeros(img.shape[:2], 'uint8')
center = (img.shape[1] // 2, img.shape[0] // 2)
cv2.circle(mask, center, 100, 255, -1)
cv2.rectangle(mask, (100, 500), (700, 1200), 255, 50)

maskedImg = cv2.bitwise_and(img, img, mask = mask)

cv2.imshow("Mask", mask)
cv2.imshow("Original image", img)
cv2.imshow("Masked image", maskedImg)
cv2.waitKey(0)
