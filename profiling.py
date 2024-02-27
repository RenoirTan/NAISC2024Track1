from src.dataprep.meta import CLEAN_PETS_PATH

import pandas as pd
from ydata_profiling import ProfileReport


pets_df = pd.read_csv(CLEAN_PETS_PATH)
profile = ProfileReport(pets_df, title="Profiling Report", explorative=True)
profile.to_file("report.html")