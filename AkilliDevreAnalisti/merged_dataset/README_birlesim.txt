Bu dataset iki kaynagin birlestirilmesiyle olusturulmustur:
1. Electronic.v2i.yolov8 (3 sinif: Led, Resistor, capacitor) - bounding box formatindaydi
2. birlesik_dataset_v3 (12 sinif) - segmentation/poligon formatindaydi

Yapilan islemler:
- Electronic dataset'teki bounding box etiketleri 4 koseli dikdortgen poligona cevrildi (segmentation formatina uyum icin)
- Sinif ID eslemesi: Led->led(7), Resistor->resistor(9), capacitor->capacitor(5)
- Birlesik dataset'in 12 sinifi degismeden korundu, Electronic'in ortak sinif isimleri bunlarla eslestirildi
- Toplam: train=5154, valid=614, test=318 goruntu

Nihai siniflar (12 adet):
0: LCD, 1: ardunio, 2: battery, 3: bottom, 4: breadboard, 5: capacitor,
6: contactor, 7: led, 8: potansiyometre, 9: resistor, 10: wires, 11: transistor

Not: 'contactor' sinifi her iki kaynak datasette de hic ornek icermiyor (sinif listesinde var ama veri yok).
