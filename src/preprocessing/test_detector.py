import cv2
from src.config import RAW_DATASET
from src.preprocessing.hand_detector import HandDetector

image_path= RAW_DATASET /"A"
sample = list(image_path.glob("*.jpg"))[0]
image= cv2.imread(str(sample))
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
detector = HandDetector()
results= detector.detect(image_rgb)
if results.multi_hand_landmarks:
    print("hand detected!")
else:
    print("no hand detected.")

