import cv2

cam = cv2.VideoCapture(0) # Varsayılan kamerayı aç

while True:
    ret, frame = cam.read() # bir kare oku

    cv2.imshow("canlı kamera", frame) #  kareyi göster

    if cv2.waitKey(1) == ord('q'): # 1ms boyunca q tuşuna basılmasını bekle
        break  # döngüden çık
    

cam.release() # kamerayı sal
