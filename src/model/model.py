from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense,Dropout

def create_model(input_shape,num_classes):
    model= Sequential([
        Dense(512, activation="relu", input_shape=(input_shape,)), Dropout(0.3),
        Dense(256, activation="relu"),Dropout(0.3),
        Dense(128,activation="relu"),
        Dense(num_classes,activation="softmax")
    ])
    model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )
    return model