from ultralytics import YOLO
import cv2
import time
from devre_analiz import sonuclari_yazdir

model = YOLO(r'C:\Users\HP\OneDrive\Belgeler\GitHub\AkilliDevreAnalizi\AkilliDevreAnalisti\runs\detect\train23\weights\best.pt')

cap = cv2.VideoCapture(0)


cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("Kamera açılıyor... Kapatmak için klavyeden 'q' tuşuna basın.")
print(" - Anlik devre analizi icin 'a' tusuna basin.")
print(" - Devre analizi her 3 saniyede bir otomatik olarak da yapilir.\n")

son_analiz_zamani = 0
ANALIZ_ARALIGI_SN = 3  # otomatik analiz araligi (saniye)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    
    results = model.predict(source=frame, save=False, show=False, conf=0.6, verbose=False)

    
    annotated_frame = results[0].plot()

    
    cv2.imshow("YOLOv8 Canli Tespit - Final Projesi", annotated_frame)

 # Belirli araliklarla otomatik devre analizi yazdir (terminali
    # her karede doldurmamak icin).
    simdi = time.time()
    if simdi - son_analiz_zamani >= ANALIZ_ARALIGI_SN:
        sonuclari_yazdir(results[0], model.names)
        son_analiz_zamani = simdi

    time.sleep(0.1)

    tus = cv2.waitKey(1) & 0xFF
  
    if tus == ord("q"):
        break
    elif tus == ord("a"):
        # Kullanici istedigi anda da analizi tetikleyebilir.
        sonuclari_yazdir(results[0], model.names)
        son_analiz_zamani = simdi

cap.release()
cv2.destroyAllWindows()