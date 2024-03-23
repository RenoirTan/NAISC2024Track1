from src.dataprep.meta import INFERRED_PETS_PATH
from src.model.data import CATEGORICAL_COLS

import pandas as pd
from ydata_profiling import ProfileReport

pets_df = pd.read_csv(INFERRED_PETS_PATH)

SELECTED_COLUMNS = {
    "Adopted",
    "AdoptionSpeed",
    "Age",
    "AgeBins",
    "Breed1",
    "Breed2",
    "BreedPure",
    "Color1",
    "Color2",
    "Color3",
    "ColorAmt",
    "DescriptionLanguage",
    "DescriptionLength",
    "DescriptionPositive",
    "DescriptionSentimentNorm",
    "Dewormed",
    "ExpectedFurLength",
    "Fee",
    "FurLength",
    "Gender",
    "Health",
    "MaturitySize",
    "NameorNO",
    "PhotoAmt",
    "PhotoAmtBins",
    "Quantity",
    "State",
    "Sterilized",
    "Type",
    "Vaccinated",
    "VideoAmt",
    "VideoAmtBins"
}

type_schema = {
    column: "categorical"
    for column in SELECTED_COLUMNS
    if column in CATEGORICAL_COLS
}

subset_df = pets_df[list(SELECTED_COLUMNS)]

profile = ProfileReport(
    subset_df,
    title="Pets EDA",
    explorative=True,
    type_schema=type_schema,
    correlations={
        "cramers": {"calculate": True},
        "pearson": {"calculate": True}
    }
)
profile.to_file("report2.html")