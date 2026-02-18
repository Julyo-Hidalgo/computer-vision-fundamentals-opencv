import cv2
from config import get_img_path, get_out_path

img = cv2.imread(get_img_path())

print(f"height {img.shape[0]}")
print(f"width {img.shape[1]}")
print(f"channels {img.shape[2]}")

cv2.imshow("Window", img)

cv2.waitKey(0)

cv2.imwrite(get_out_path('out.jpg'), img)
