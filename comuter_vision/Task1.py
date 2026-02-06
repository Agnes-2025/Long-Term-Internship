import cv2
import numpy as np

# Read two images in grayscale
img1 = cv2.imread("image\sun.jpg", 1)
img2 = cv2.imread("image\moon.jpg", 1)

# Resize second image to match first image dimensions
height, width = img1.shape[:2] #height and width No need of channels
img2 = cv2.resize(img2, (width, height)) #Resizes width and height same as the first image

# Combine images horizontally (side by side)
combined_image = np.hstack((img1, img2))#horizontal stacking(Places img1 on the left and img2 on the right)

# Display the combined image
cv2.imshow("2 images", combined_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
