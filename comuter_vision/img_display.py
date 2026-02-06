import cv2
img = cv2.imread("image\Flower.jpg",0)
#imread will take two parameters
#1st parametr is image path,
#2nd parameter is flag
print(img) #This prints the image data in the form of a NumPy array
cv2.imshow('window_name', img) #This displays the image in a window.
#display the image
#2 parameters as input
#1st parameter is window name
#2nd parameter is variable
cv2.waitKey(0) #here 0 means wait forever
cv2.destroyAllWindows() #This closes all OpenCV windows after a key is pressed

#0 means → read image in GRAYSCALE
#1 → Color image (default)
#0 → Grayscale image
#-1 → Read image as it is (with transparency)


