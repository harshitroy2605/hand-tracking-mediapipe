import cv2
from cvzone.HandTrackingModule import HandDetector



cap = cv2.VideoCapture(0)

detector = HandDetector(maxHands = 1 , detectionCon = 0.8 )


while True:
    success,img =  cap.read()

    hands , img = detector.findHands(img)

    cv2.imshow('hand tracking',img)
    cv2.waitKey(1)