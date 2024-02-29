import pickle

import pandas as pd

from src.dataprep.meta import SKMODEL_PATH, SKMODEL_SPEED_PATH

def load_binary_pipeline():
    with SKMODEL_PATH.open("rb") as f:
        return pickle.load(f)


def load_speed_pipeline():
    with SKMODEL_SPEED_PATH.open("rb") as f:
        return pickle.load(f)


def predict(pipeline, pets_df: pd.DataFrame):
    return pipeline.predict(pets_df)


def predict_proba(pipeline, pets_df: pd.DataFrame):
    return pipeline.predict_proba(pets_df)