import cv2 
import numpy as np
from pathlib import Path
from tqdm import tqdm
from src.config import RAW_DATASET,LANDMARK_DATASET
from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.landmark_extractor import LandmarkExtractor

class DatasetBuilder:
    def __init__(self):
        self.detector = HandDetector()
        self.extractor = LandmarkExtractor()
        self.total_images = 0
        self.processed = 0
        self.skipped = 0

    def build(self):
        classes = sorted([folder for folder in RAW_DATASET.iterdir() if folder.is_dir() ])

        for class_folder in classes:
            output_folder = LANDMARK_DATASET/class_folder.name
            output_folder.mkdir(parents=True,exist_ok=True)
            image_files = list(class_folder.glob("*.jpg"))
            print(f"\nprocessing class:{class_folder.name}")

            for image_path in tqdm(image_files):
                self.total_images +=1
                image = cv2.imread(str(image_path))
                if image is None:
                    self.skipped +=1
                    continue

                image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

                results = self.detector.detect(image_rgb)

                landmarks = self.extractor.extract(results)

                if landmarks is None:
                    self.skipped += 1
                    continue

                output_path = output_folder / (image_path.stem + ".npy")

                np.save(output_path, landmarks)

                self.processed += 1

        print(f"Total Images   : {self.total_images}")
        print(f"Processed      : {self.processed}")
        print(f"Skipped        : {self.skipped}")