

import cv2

image = cv2.imread("image/girl1.jpg", 0)

#line
cv2.line(image,(50,70), (200,50), (255,0,0),5)

#rectangle
cv2.rectangle(image, (60, 60), (140, 260), 255, 3)

# Square 
cv2.rectangle(image, (170, 80), (270, 180), 255, 3)

# Circle 
cv2.circle(image, (330, 170), 45, 255, 3)

#Text
cv2.putText(image, "Hello OpenCV", (50, 50), cv2.FONT_HERSHEY_SIMPLEX,1,(0, 255, 0),2 )   # green text (BGR)
    

cv2.imshow("Shapes", image)
cv2.imwrite("image/new_girl1.jpg", image)

cv2.waitKey(0)
cv2.destroyAllWindows()






































































    
