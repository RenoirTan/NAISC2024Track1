import tensorflow as tf
from tensorflow.keras.layers import Dense, Dropout


def create_model(n_categories: int = 2):
    return tf.keras.models.Sequential([
        Dense(128, activation="relu"),
        Dropout(0.5),
        Dense(n_categories, activation="softmax"),
    ])
    

def compile_model(model):
    return model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )