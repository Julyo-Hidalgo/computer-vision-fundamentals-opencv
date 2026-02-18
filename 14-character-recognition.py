import cv2
import numpy as np
from PIL import Image
import pytesseract 
from config import get_img_path

img = cv2.imread(get_img_path('text.jpg'))
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blurredImg = cv2.GaussianBlur(img, (3, 3), 0)

(T, treatedImg ) = cv2.threshold(blurredImg, 80, 255, cv2.THRESH_OTSU)

treatedImg = cv2.bitwise_not(treatedImg)

cv2.imshow("Processed", treatedImg)
cv2.waitKey(0)

custom_config = r'--oem 3 --psm 11'

print("Resultado:")
print(pytesseract.image_to_string(treatedImg, lang='por', config=custom_config))
