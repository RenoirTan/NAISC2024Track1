import pickle

import pandas as pd
import tensorflow as tf
from tensorflow.keras.layers import Dense, Dropout

from src.dataprep.meta import SKPREPROCESS_PATH, TFMODEL_PATH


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


def load_preprocessor():
    with SKPREPROCESS_PATH.open("rb") as f:
        return pickle.load(f)


def load_model():
    return tf.keras.saving.load_model(str(TFMODEL_PATH))


def transform(col_trans, pets_df: pd.DataFrame):
    return col_trans.transform(pets_df)


def predict(model, pets):
    return model.predict(pets)