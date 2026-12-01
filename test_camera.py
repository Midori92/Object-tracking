import cv2
import time

cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

if not cap.isOpened():
    print("Impossible d'ouvrir la caméra")
    exit()

print("Caméra ouverte !")

time.sleep(2)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Impossible de lire la frame")
        time.sleep(0.5)
        continue

    print("Frame récupérée :", frame.shape)

    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()