import cv2

import numpy as np

img1 = cv2.imread(r"image\Flower.jpg",1)

img2 = cv2.imread(r"image\Flower.jpg",1)

img3 = img1+img2

print (img3)

cv2.imshow('Flower',img3)

cv2.waitKey (0)

cv2.destroyAllWindows()
