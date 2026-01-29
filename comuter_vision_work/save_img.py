
import cv2
image = cv2.imread("image/girl1.jpg", 0)
cv2.imshow("window name", image)
cv2.imwrite("image/new_girl1.jpg", image)  # imwrite is to save the image
cv2.waitKey(0)
cv2.destroyAllWindows()












































    
