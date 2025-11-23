
import cv2

videoCapture = cv2.VideoCapture("Screen Recording 2025-10-19 095528.mp4")

while True:
    if not videoCapture.isOpened():
        print("There is no file, please check again!")
        break
    # - getting EACH frame from your file 1 by 1
    status, frame = videoCapture.read()
    if not status:
        print("There is nothing to reieve")
        break
    cv2.imshow("frame",frame)
    key = cv2.waitKey(100) # -  waitkey does NOT give you the name of the key, it gives you the key CODE
    print(key)
    if key == 32: # - 32 is the key code for SPACE BAR
        exit()

videoCapture.release()
cv2.destroyAllWindows()
