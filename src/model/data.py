"""
Loading of data.
"""


import typing as t

import pandas as pd


"""
EVIDENCE_COLS = {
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
}

EVIDENCE_COLS_2 = {
    "Type",
    "AgeBins",
    "BreedBins",
    # "Gender",
    # "Color1",
    # "MaturitySize",
    "FurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    # "FeeBins",
    "StateBins",
    # "VideoAmtBins",
    "PhotoAmtBins",
    # "BreedPure",
    # "ColorAmt",
    # "NameorNO"
}
"""

_ecoli = {
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    # "FurLength",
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
    "NameorNO",
    # "DescriptionLength",
    # "DescriptionSentimentNorm",
    # "DescriptionLanguage"
}

BASE_EVIDENCE_COLS = _ecoli | {"FurLength"}
EFUR_EVIDENCE_COLS = _ecoli | {"ExpectedFurLength"}
DESC_EVIDENCE_COLS = (
    _ecoli | {"FurLength", "DescriptionLengthBins", "DescriptionSentimentNorm", "DescriptionLanguage"}
)
EFDC_EVIDENCE_COLS = _ecoli | {
    "ExpectedFurLength",
    "DescriptionLengthBins",
    "DescriptionSentimentNorm",
    "DescriptionLanguage"
}

LABEL_COL = "Adopted"

CATEGORICAL_COLS = {
    "Type",
    "TypeName",
    "AgeBins",
    "Breed1",
    "Breed2",
    "Gender",
    "Color1",
    "ColorName",
    "Color2",
    "Color3",
    "MaturitySize",
    "MaturitySizeName",
    "FurLength",
    "FurLengthName",
    "ExpectedFurLength",
    "ExpectedFurLengthName",
    "Vaccinated",
    "VaccinatedName",
    "Dewormed",
    "DewormedName",
    "Sterilized",
    "SterilizedName",
    "Health",
    "HealthName",
    "QuantityBins",
    "FeeBins",
    "State",
    "StateName",
    "StateBins",
    "StateBinsName",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure"
    "NameorNO",
    "Adopted",
    "AdoptedName",
    "DescriptionPositive",
    "DescriptionLanguage",
    "DescriptionLengthBins",
}

NUMERICAL_COLS = {
    "Age",
    "Quantity",
    "Fee",
    "State",
    "VideoAmt",
    "PhotoAmt",
    "ColorAmt",
    "AdoptionSpeed",
    "DescriptionLength",
    "DescriptionSentiment",
    "DescriptionSentimentNorm",
}

"""
PROCESSED_CATEGORICAL_COLS = {
    "Type",
    "TypeName",
    "AgeBins",
    "Breed1",
    "Breed2",
    "Color1",
    "ColorName",
    "Color2",
    "Color3",
    "MaturitySizeName",
    "FurLengthName",
    "VaccinatedName",
    "DewormedName",
    "SterilizedName",
    "HealthName",
    "QuantityBins",
    "FeeBins",
    "State",
    "StateName",
    "StateBins",
    "StateBinsName",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure"
    "NameorNO",
    "Adopted",
    "AdoptedName",
    "DescriptionLanguage",
}

PROCESSED_NUMERICAL_COLS = {
    "Age",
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
    "ColorAmt",
    "AdoptionSpeed",
    "DescriptionLength",
    "DescriptionSentiment",
    "DescriptionSentimentNorm",
}
"""


def extract(pets_df: pd.DataFrame, columns: t.List[str]):
    labels = pets_df[LABEL_COL].values.tolist()
    evidence = [pets_df.loc[i, list(columns)] for i in pets_df.index]
    return evidence, labels
