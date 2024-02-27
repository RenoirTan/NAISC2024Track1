import pandas as pd


EVIDENCE_COLS = [
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "FurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    "FeeBins",
    "State",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure",
    "ColorAmt",
    "NameorNO"
]

LABEL_COL = "Adopted"

CATEGORICAL_COLS = [
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "FurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    "FeeBins",
    "State",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure",
    "ColorAmt",
    "NameorNO"
]


def extract(pets_df: pd.DataFrame):
    labels = pets_df[LABEL_COL].values.tolist()
    evidence = [pets_df.loc[i, EVIDENCE_COLS] for i in pets_df.index]
    return evidence, labels
