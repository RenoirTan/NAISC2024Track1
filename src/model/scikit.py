import pickle

from src.dataprep.meta import SKMODEL_PATH

def load_pipeline():
    with SKMODEL_PATH.open("rb") as f:
        return pickle.load(f)
