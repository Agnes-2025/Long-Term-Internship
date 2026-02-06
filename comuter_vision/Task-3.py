
import cv2

cap = cv2.VideoCapture(r"C:\Users\K AGNES\Desktop\comuter_vision_work\beautiful scenario.mp4")

if not cap.isOpened():
    print("❌ Error: Video file not opened")
    exit()

width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 25   # force fps

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter("output2_video.avi", fourcc, fps, (width, height))

while True:
    ret, frame = cap.read()
    if not ret:
        print("Video ended or frame not read")
        break

    center_x = width // 2
    center_y = height // 2

    cv2.line(frame, (center_x - 100, center_y),
             (center_x + 100, center_y), (255,0,0), 3)

    cv2.rectangle(frame, (center_x - 120, center_y - 60),
                   (center_x + 120, center_y + 60), (0,255,0), 3)

    cv2.rectangle(frame, (center_x - 50, center_y - 50),
                   (center_x + 50, center_y + 50), (0,0,255), 3)

    cv2.circle(frame, (center_x, center_y), 70, (255,255,0), 3)

    cv2.putText(frame, "Video Processing - Agnes",
                (50,50), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,0,0), 2)

    cv2.imshow("Output Video", frame)
    out.write(frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()

