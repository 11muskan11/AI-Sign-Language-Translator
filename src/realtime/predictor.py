import numpy as np
from tensorflow.keras.models import load_model

model = load_model("models/asl_model.keras")
classes = np.load("models/classes.npy", allow_pickle=True)

class Predictor:
    def predict(self, landmarks):
        if landmarks is None:
            return "", 0.0

        landmarks = landmarks.reshape(1, -1)
        prediction = model.predict(landmarks, verbose=0)
        index = np.argmax(prediction)
        confidence = float(prediction[0][index])
        label = classes[index]
        return label, confidence