# ===========================
# cv_realtime.py
#============================

import torch
import cv2
import sys
import os
from datetime import datetime


# Load Yolov5 samll model (Pretrained on COCO dataset)
model  = torch.hub.load('ultralytics/yolov5', 'yolov5s')

# Input souce: webcam(0), image_path or video_path
if len(sys.argv) > 1:
    source = sys.argv[1]
else:
    source = 0

# intialze webcam 
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print(f'Failed to open source {source}')
    sys.exit(1)    
print('Starting real time detection.... press q to quit')

# Create output folder if not exists
#C:\Users\LENOVO\Documents\Projects\Bridge\AI\CV\screenshots
ROOT = os.path.expanduser('~')
output_dir = os.path.join(ROOT,'Documents', 'Projects','Bridge', 'AI', 'CV', 'screenshots')
os.makedirs(output_dir, exist_ok=True)


while True:
    ret, frame = cap.read()
    if not ret:
        print('Failed to grab frame')
        break
    
    # Run detection
    results = model(frame)
    
    output_frame = results.render()[0]
    # Display results
    cv2.imshow('YOLOv5 Real-Time Detection', results.render()[0]) 
    
    # Print detectied objects in console
    print(results.pandas().xyxy[0][['name', 'confidence']])
    
    # Key Controls 
    key = cv2.waitKey(1) & 0xFF 
    if key == ord('q'):
        break
    elif key == ord('s'):
        timestamp =  datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(output_dir, f'output_{timestamp}.jpg')
        cv2.imwrite(filename, output_frame)
    
    
# relase resources
cap.release()
cv2.destroyAllWindows()    