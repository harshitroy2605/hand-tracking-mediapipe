import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0) #starting video from webcam

detector = HandDetector(maxHands = 1 , detectionCon = 0.8 ) #detector class


while True: #continuous loop for continuous video 
    success,img =  cap.read()  

    hands , img = detector.findHands(img) #finding hand and marking it

    cv2.imshow('hand tracking',img)       #showing output
    cv2.waitKey(1)                        #ending video stream

print("added this section to test branch")