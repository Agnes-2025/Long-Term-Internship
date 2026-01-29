
import cv2

cam = cv2.VideoCapture(0)

# Get frame width and height
width  = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Define codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('image/output.avi', fourcc, 20.0, (width, height))

import cv2

cam = cv2.VideoCapture(0)

# Video saving
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('image/output.avi', fourcc, 20.0, (640, 480))

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # TEXT (TOP)
    cv2.putText(frame, "Hi! I am Agnes",
                (180, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (0, 255, 0), 2)

    # LINE (CENTER)
    cv2.line(frame,
             (220, 240),
             (420, 240),
             (255, 0, 0), 5)

    # RECTANGLE (CENTER)
    cv2.rectangle(frame,
                  (200, 180),
                  (440, 300),
                  255, 3)

    # SQUARE (CENTER ABOVE)
    cv2.rectangle(frame,
                  (290, 110),
                  (350, 170),
                  255, 3)

    # CIRCLE (CENTER BELOW)
    cv2.circle(frame,
               (320, 340),
               40,
               255, 3)

    out.write(frame)
    cv2.imshow('camera', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
out.release()
cv2.destroyAllWindows()


    






