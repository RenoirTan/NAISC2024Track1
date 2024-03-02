"""
Create, load and use the tensorflow models.
"""


import pickle
import typing as t

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
import tensorflow as tf
from tensorflow.keras.layers import Dense, Dropout

from src.dataprep.meta import SKPREPROCESS_PATH, SKPREPROCESS_REGRS_PATH, SKPREPROCESS_SPEED_PATH, TFMODEL_PATH, TFMODEL_REGRS_PATH, TFMODEL_SPEED_PATH
from .output import closest_adoption_speed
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


def load_binary_preprocessor() -> ColumnTransformer:
    with SKPREPROCESS_PATH.open("rb") as f:
        return pickle.load(f)


def load_speed_preprocessor() -> ColumnTransformer:
    with SKPREPROCESS_SPEED_PATH.open("rb") as f:
        return pickle.load(f)
    
    
def load_regrs_preprocessor() -> ColumnTransformer:
    with SKPREPROCESS_REGRS_PATH.open("rb") as f:
        return pickle.load(f)


def load_preprocessor(
    model_type: ModelType = "binary",
    model_output: ModelOutput = "classifier"
) -> ColumnTransformer:
    if model_type == "binary" and model_output == "regressor":
        raise ValueError("no binary regression model")
    return (
        load_regrs_preprocessor() if model_output == "regressor" else
        load_speed_preprocessor() if model_type == "speed" else load_binary_preprocessor()
    )


def load_binary_model():
    return tf.keras.models.load_model(str(TFMODEL_PATH))


def load_speed_model():
    return tf.keras.models.load_model(str(TFMODEL_SPEED_PATH))


def load_regrs_model():
    return tf.keras.models.load_model(str(TFMODEL_REGRS_PATH))


def load_model(model_type: ModelType = "binary", model_output: ModelOutput = "classifier"):
    if model_type == "binary" and model_output == "regressor":
        raise ValueError("no binary regression model")
    return (
        load_regrs_model() if model_output == "regressor" else
        load_speed_model() if model_type == "speed" else load_binary_model()
    )


def transform(col_trans: ColumnTransformer, pets_df: pd.DataFrame):
    return col_trans.transform(pets_df).toarray()


def predict_classifier(model, transformed_evidence) -> t.List[t.Tuple[int, np.ndarray]]:
    probabilities = model.predict(transformed_evidence)
    return [(int(np.argmax(probs)), probs) for probs in probabilities]


def predict_regressor(model, transformed_evidence) -> t.List[t.Tuple[int, float]]:
    raws = model.predict(transformed_evidence)
    return [(closest_adoption_speed(raw[0]), float(raw[0])) for raw in raws]