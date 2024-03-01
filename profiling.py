from src.dataprep.meta import INFERRED_PETS_PATH

import pandas as pd
from ydata_profiling import ProfileReport

pets_df = pd.read_csv(INFERRED_PETS_PATH)

subset_df = pets_df[[
    "Adopted",
    "AdoptionSpeed",
    "Age",
    "Breed1",
    "Breed2",
    "BreedPure",
    "Color1",
    "Color2",
    "Color3",
    "ColorAmt",
    "DescriptionLanguage",
    "DescriptionLength",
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
    "Quantity",
    "State",
    "Sterilized",
    "Type",
    "Vaccinated",
    "VideoAmt"
]]

profile = ProfileReport(subset_df, title="Profiling Report", explorative=True)
profile.to_file("report.html")