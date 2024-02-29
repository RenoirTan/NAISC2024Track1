import pandas as pd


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

EVIDENCE_COLS_3 = {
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
    "NameorNO",
    "DescriptionLength",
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
    "DescriptionLanguage",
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


def extract(pets_df: pd.DataFrame):
    labels = pets_df[LABEL_COL].values.tolist()
    evidence = [pets_df.loc[i, list(EVIDENCE_COLS)] for i in pets_df.index]
    return evidence, labels
