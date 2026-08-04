import os
from pathlib import Path
import cv2
import matplotlib.pyplot as plt

# dataset path
DATASET_PATH= Path("dataset/raw/asl_alphabet_train")

# checking if dataset exists
if not DATASET_PATH.exists():
    print("dataset folder not found!")
    exit()

# get all class folders
classes=sorted([
    folder.name for folder in DATASET_PATH.iterdir()
    if folder.is_dir()
])

print("=" * 50)
print("ASL DATASET INFORMATION")
print("=" * 50)
print(f"\ntotal classes:{len(classes)}")
print("\n classes:")
for cls in classes:
    print(cls)

# count images
print("\n"+"=" * 50)
print("IMAGE COUNT")
print("=" * 50)

total_images = 0
for cls in classes:
    class_path = DATASET_PATH / cls
    image_count = len(list(class_path.glob("*")))
    total_images += image_count
    print(f"{cls:<10} : {image_count}")
print("\n total images:", total_images)

# display sample image
sample_class = classes[0]
sample_folder = DATASET_PATH/sample_class
sample_image= list(sample_folder.glob("*"))[0]
image = cv2.imread(str(sample_image))
image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
print("\n Image shape:", image_rgb.shape)

plt.imshow(image_rgb)
plt.title(f"sample class:{sample_class}")
plt.axis("off")
plt.show()