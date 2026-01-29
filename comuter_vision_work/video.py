import cv2
cam = cv2.VideoCapture(0)
while True: #to store multiple images we use loop
    ret, frame = cam.read()

    #Line
    cv2.line(frame,(50,70), (200,50), (255,0,0),5)
    
    #Text
    cv2.putText(frame, "Hi! I am Agnes", (50, 50), cv2.FONT_HERSHEY_SIMPLEX,1,(0, 255, 0),2 )
    
    #rectangle
    cv2.rectangle(frame, (60, 60), (140, 260), 255, 3)

    # Square 
    cv2.rectangle(frame, (170, 80), (270, 180), 255, 3)

    # Circle 
    cv2.circle(frame, (330, 170), 45, 255, 3)
    
    cv2.imshow('camera',frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
    






