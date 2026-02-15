import os
from ultralytics import YOLO

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "weights/best.pt"
)

def load_model():
    model = YOLO(MODEL_PATH)
    print("✅ Hybrid YOLOv8 + KAN model loaded successfully")
    return model
