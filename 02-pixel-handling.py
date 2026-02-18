import cv2
from config import get_img_path, get_out_path

img = cv2.imread(get_img_path())

print(img[0, 0])

for y in range(0, img.shape[0]):
    for x in range(0, img.shape[1]):
        img[y, x] = (x%256,y%256,x%256)

cv2.imshow("Manipulating all colors", img)

cv2.waitKey(0)

cv2.imwrite(get_out_path('out.jpg'), img)

img = cv2.imread(get_img_path())

for y in range(0, img.shape[0]):
    for x in range(0, img.shape[1]):
        img[y, x] = (0, y*x % 256, 0)

cv2.imshow("Green style", img)

cv2.waitKey(0)

cv2.imwrite(get_out_path('out2.jpg'), img)

img = cv2.imread(get_img_path())

for y in range(0, img.shape[0], 10):
    for x in range(0, img.shape[1], 10):
        img[y : y + 5, x : x + 5] = (0, 255, 255)

cv2.imshow("Yellow dots", img)

cv2.waitKey(0)

cv2.imwrite(get_out_path('out3.jpg'), img)
