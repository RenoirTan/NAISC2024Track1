"""
Load and use the scikit-learn models.
"""


import pickle
import typing as t

import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline

from src.dataprep.meta import SKMODEL_PATH, SKMODEL_REGRS_PATH, SKMODEL_SPEED_PATH
from .output import closest_adoption_speed
from .switches import ModelOutput, ModelType

def load_binary_pipeline() -> Pipeline:
    with SKMODEL_PATH.open("rb") as f:
        return pickle.load(f)


def load_speed_pipeline() -> Pipeline:
    with SKMODEL_SPEED_PATH.open("rb") as f:
        return pickle.load(f)
    

def load_regrs_pipeline() -> Pipeline:
    with SKMODEL_REGRS_PATH.open("rb") as f:
        return pickle.load(f)


def load_pipeline(
    model_type: ModelType = "binary",
    model_output: ModelOutput = "classifier"
) -> Pipeline:
    if model_type == "binary" and model_output == "regressor":
        raise ValueError("no binary regression model")
    return (
        load_regrs_pipeline() if model_output == "regressor" else
        load_speed_pipeline() if model_type == "speed" else load_binary_pipeline()
    )


def predict_classifier(
    pipeline: Pipeline,
    pets_df: pd.DataFrame
) -> t.List[t.Tuple[int, np.ndarray]]:
    probabilities = pipeline.predict_proba(pets_df)
    return [(int(np.argmax(probs)), probs) for probs in probabilities]


def predict_regressor(pipeline: Pipeline, pets_df: pd.DataFrame) -> t.List[t.Tuple[int, float]]:
    raws = pipeline.predict(pets_df)
    return [(closest_adoption_speed(raw), raw) for raw in raws]