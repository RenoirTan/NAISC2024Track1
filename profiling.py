from src.dataprep.meta import PROCESSED_PETS_PATH

import pandas as pd
from ydata_profiling import ProfileReport

pets_df = pd.read_csv(PROCESSED_PETS_PATH)

subset_df = pets_df[[
    "AdoptionSpeed",
    "Type",
    "Age",
    "Breed1",
    "Breed2",
    "Gender",
    "Color1",
    "Color2",
    "Color3",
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
    "NameorNO",
    "Adopted"
]]

profile = ProfileReport(subset_df, title="Profiling Report", explorative=True)
profile.to_file("report.html")