import cv2
print('cv2 imported successfully')

cap = cv2.VideoCapture(0)
ret, frame = cap.read()
print(frame.shape)