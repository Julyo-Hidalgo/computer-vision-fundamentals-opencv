import cv2
import numpy as np
import mahotas
from config import get_img_path

img = cv2.imread(get_img_path('dice.png'))

# step 1: convert img to grayscale
grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# step 2: apply blurring
blurredImg = cv2.blur(grayImg, (9, 9))

# step 3: img binarization
threshold = mahotas.thresholding.rc(blurredImg )
binarizedImg = blurredImg .copy() 
binarizedImg[binarizedImg > threshold] = 255
binarizedImg[binarizedImg < threshold] = 0 
binarizedImg = np.bitwise_not(binarizedImg)

# step 4: edge detection
canny = cv2.Canny(binarizedImg, 70, 150)

output = np.vstack([np.hstack([grayImg, blurredImg]), np.hstack([binarizedImg, canny])])

cv2.imshow("4 completed steps", output)
cv2.waitKey(0)

# step 5: detecting and counting objects
contours, hierarchy = cv2.findContours(canny, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

contouredObjectsImg = cv2.drawContours(img, contours, -1, (255, 0, 0), 2)

cv2.imshow(str(len(contours)) + " counted contours (including external and internal)", contouredObjectsImg )
cv2.waitKey(0)

flatHierarchy = hierarchy[0]

diceQty = len(flatHierarchy[flatHierarchy[:,3] == -1])
print(f"Dice quantity: {diceQty}")

externalParentIndexes = [i for i, v in enumerate(flatHierarchy) if v[3] == -1] 

internalParentIndexes = [i for i, v in enumerate(flatHierarchy) if v[3] in externalParentIndexes]

SumOfDice = len([elt for elt in flatHierarchy if elt[3] in internalParentIndexes])
print(f"Sum of the numbers of dice: {SumOfDice}")
