import cv2
from ultralytics import YOLO

cap = cv2.VideoCapture('D:\computer vision bootcamp\madryt 1.mp4')

model = YOLO("yolov8n.pt")

while True:
    ret, frame = cap.read()
    # results = model(frame) detects all things
    results = model(frame, classes=[0]) # only person will be detected as class 0 is for person
    annotated_frame = results[0].plot()
    cv2.imshow("Video Feed", annotated_frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()