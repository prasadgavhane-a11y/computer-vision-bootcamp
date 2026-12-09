import cv2
from ultralytics import YOLO

model = YOLO('yolov8n.pt')

image = cv2.imread("D:\computer vision bootcamp\lena.jpg")

results = model(image)

annotated_image = results[0].plot()

cv2.imshow("Annotated image", annotated_image)

cv2.waitKey(0)

cv2.destroyAllWindows()



"""
Step-by-Step Breakdown of What Occurredcv2.imread("lena.jpg") returned None: Unlike Python's built-in open(), OpenCV does not raise a FileNotFoundError if a file is missing, unreadable, 
or in a different working directory.
 It simply returns None. 
Common causes include:lena.jpg 
isn't in the current working directory where you ran the script (or has a different extension like lena.png or lenna.jpg).
Your terminal/IDE's working directory differs from where the .py file is
 saved.model(None) triggered Ultralytics' default source fallback: When source / image is missing or None, Ultralytics logs a warning (often easy to miss amid model output) and defaults to its sample image—typically bus.jpg (from Ultralytics' assets/URL). 
  results[0].plot() annotated that fallback image: results[0] held the predictions for the sample image, so .plot() drew bounding boxes on it and cv2.imshow displayed that "random" image instead of Lena.


"""