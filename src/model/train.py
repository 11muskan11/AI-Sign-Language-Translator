import os 
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.utils import to_categorical
from src.model.model import create_model

LANDMARK_PATH ="dataset/landmarks"
X=[]
y=[]
print("loading landmark dataset")

for label in os.listdir(LANDMARK_PATH):
    folder = os.path.join(LANDMARK_PATH,label)

    if not os.path.isdir(folder):
        continue
    for file in os.listdir(folder):
        if file.endswith(".npy"):
            data=np.load(os.path.join(folder, file))
            X.append(data)
            y.append(label)

X= np.array(X)
y=np.array(y)

print("total sample:",len(X))
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

num_classes = len(np.unique(y_encoded))

y_cat = to_categorical(y_encoded)

X_train, X_test, y_train, y_test = train_test_split(X,y_cat,test_size=0.2,random_state=42)

model = create_model(X_train.shape[1],num_classes)

model.summary()

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=25,
    batch_size=32
)

os.makedirs("models", exist_ok=True)
model.save("models/asl_model.keras")

np.save("models/classes.npy", encoder.classes_)

print("Model Saved Successfully.")
