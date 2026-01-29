import cv2

cap = cv2.VideoCapture("beautiful scenario.mp4")

if not cap.isOpened():
    print("❌ Error: Video file not opened")
    exit()

width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 25

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter("output-3.avi", fourcc, fps, (width, height))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # -------- BLACK & WHITE --------
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    frame = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # -------- CENTER --------
    center_x = width // 2
    center_y = height // 2

    # -------- SHAPES --------
    cv2.line(frame, (center_x - 100, center_y),
             (center_x + 100, center_y), (255,255,255), 3)

    cv2.rectangle(frame, (center_x - 120, center_y - 60),
                   (center_x + 120, center_y + 60), (255,255,255), 3)

    cv2.rectangle(frame, (center_x - 50, center_y - 50),
                   (center_x + 50, center_y + 50), (255,255,255), 3)

    cv2.circle(frame, (center_x, center_y),
               70, (255,255,255), 3)

    # -------- TEXT --------
    cv2.putText(frame, "Black & White Video - Agnes",
                (50,50), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,0,0), 2)

    cv2.imshow("Black & White Video", frame)
    out.write(frame)

    if cv2.waitKey(3) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()
