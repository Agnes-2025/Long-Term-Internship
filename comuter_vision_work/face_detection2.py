#haarcascade.xml(it is an xml file & keeps the file as minimum)it is a machine learning file based by object detection
#by opencv
#it works using haar-like features (edges, lines, triangles)
# trained withe +ve & -ve images
#uses cascade classifier for rejections
#works on CPU
import cv2
face_cascade = cv2.CascadeClassifier(r"data\haarcascade_frontalface_default.xml")
cam = cv2.VideoCapture(0)
while True: #to store multiple images we use loop
    ret, frame = cam.read()
    if cv2.waitKey(1) & 0xFF == ord('q'):
       
        cam.release()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face = face_cascade.detectMultiScale(gray,
                                             scaleFactor = 1.1,
                                             minNeighbors = 5,
                                             minSize = (30,30))
    for(x,y,w,h) in face:
        cv2.rectangle(frame,(x,y), (x+w,y+h), (0,255,0),2)

    cv2.imshow("faces",frame)
cv2.waitKey(0)
cv2.destroyAllWindows()

