import cv2 
from src.config import RAW_DATASET
from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.landmark_extractor import LandmarkExtractor

# loading a sample image from class A
image_path = list((RAW_DATASET/"A").glob("*.jpg"))[0]
image= cv2.imread(str(image_path))
image_rgb= cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
detector = HandDetector()
extractor = LandmarkExtractor()
results= detector.detect(image_rgb)
landmarks = extractor.extract(results)

if landmarks is None:
    print("no hand detected")
else:
    print("hand detected")
    print("feature vector shape:",landmarks.shape)
    print("first 10 values:")
    print(landmarks[:10])