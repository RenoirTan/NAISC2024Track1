import pickle
import typing as t

import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.layers import Dense, Dropout

from src.dataprep.meta import SKPREPROCESS_PATH, SKPREPROCESS_SPEED_PATH, TFMODEL_PATH, TFMODEL_SPEED_PATH
from .switches import ModelOutput, ModelType


def create_model(type: ModelType = "binary", output: ModelOutput = "classifier"):
    if type not in {"binary", "speed"}:
        raise ValueError(f"unknown model type: {type}")
    final_units = 1 if output == "regressor" else (2 if type == "binary" else 5)
    final_activation = "softmax" if output == "classifier" else None
    return tf.keras.models.Sequential([
        Dense(64, activation="relu"),
        Dense(64, activation="relu"),
        Dense(64, activation="relu"),
        Dropout(0.5),
        Dense(final_units, activation=final_activation),
    ])
    

def compile_model(model, output: ModelOutput = "classifier"):
    loss_function = "categorical_crossentropy" if output == "classifier" else "mean_squared_error"
    metrics = ["accuracy"] if output == "classifier" else ["mean_squared_error"]
    return model.compile(
        optimizer="adam",
        loss=loss_function,
        metrics=metrics
    )


def load_preprocessor():
    with SKPREPROCESS_PATH.open("rb") as f:
        return pickle.load(f)


def load_speed_preprocessor():
    with SKPREPROCESS_SPEED_PATH.open("rb") as f:
        return pickle.load(f)


def load_model():
    return tf.keras.saving.load_model(str(TFMODEL_PATH))


def load_speed_model():
    return tf.keras.saving.load_model(str(TFMODEL_SPEED_PATH))


def transform(col_trans, pets_df: pd.DataFrame):
    return col_trans.transform(pets_df)


def predict_proba(model, pets):
    return model.predict(pets)


def predict_best(model, pets):
    proba = predict_proba(model, pets)
    return np.array([np.argmax(p) for p in proba])


def predict(model, pets):
    return model.predict(pets)