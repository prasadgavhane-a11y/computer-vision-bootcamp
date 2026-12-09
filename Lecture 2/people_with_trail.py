import cv2
from ultralytics import YOLO
import numpy as np
from collections import defaultdict, deque

model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture("walkers_high_res.mp4")

id_map = {}
nex_id = 1

trail = defaultdict(lambda: deque(maxlen=30))
appear = defaultdict(int)

while True:

    ret, frame = cap.read()
    res = model.track(frame, classes=[0], persist=True, verbose=False,tracker="bytetrack.yaml")
    annotated_frame = frame.copy()

    if res[0].boxes.id is not None:
        boxes = res[0].boxes,xyxy.numpy()
        ids = res[0].boxes.id.numpy()

        for box, oid in zip(boxes, ids):
            x1, y1, x2, y2 = map(int, box)
            cx, cy =(x1+x2)//2, (y1+y2)//2

            appear[oid] += 1

            if appear[oid] >= 5 and oid not in id_map:
                id_map[oid] = nex_id
                nex_id += 1


            # Update the trail for this ID
            trail[id].append((int(box.xyxy[0]), int(box.xyxy[1])))
            appear[id] += 1
