import pandas as pd


EVIDENCE_COLS = [
    "Type",
    "Age",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "FurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "Quantity",
    "Fee",
    "State",
    "VideoAmt",
    "PhotoAmt",
    "BreedPure",
    "ColorAmt",
    "NameorNO"
]

LABEL_COL = "Adopted"


def extract(pets_df: pd.DataFrame):
    labels = pets_df[LABEL_COL].values.tolist()
    evidence = [pets_df.loc[i, EVIDENCE_COLS] for i in pets_df.index]
    return evidence, labels
