from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('yolov8n.pt')

    model.train(
        data=r'C:\Users\HP\OneDrive\Belgeler\GitHub\AkilliDevreAnalizi\AkilliDevreAnalisti\merged_dataset\data.yaml', 
        epochs=30,        
        imgsz=320,
        batch=4,
        workers=0,
        device='cpu',
        patience=5,
        cache=True,
    )