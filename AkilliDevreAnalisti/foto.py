from ultralytics import YOLO
import cv2
from devre_analiz import sonuclari_yazdir


model = YOLO(r'C:\Users\HP\OneDrive\Belgeler\GitHub\AkilliDevreAnalizi\AkilliDevreAnalisti\runs\detect\train33\weights\best.pt')


resim_yolu = r'C:\Users\HP\OneDrive\Desktop\Ekran görüntüsü 2026-06-22 121113.png'  # Analiz edilecek resmin yolu


results = model.predict(source=r'C:\Users\HP\OneDrive\Desktop\Ekran görüntüsü 2026-06-22 121113.png', save=True, conf=0.25, verbose=False)


# Tespit edilen elemanlari Turkce aciklamalariyla ve tahmini devre
# tipiyle birlikte konsola yazdir.
sonuclari_yazdir(results[0], model.names)

print("İşlem tamam! Sonuç 'runs/detect/predict' klasörüne kaydedildi.")