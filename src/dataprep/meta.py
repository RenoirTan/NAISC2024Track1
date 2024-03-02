"""
Useful constants :)
"""


from pathlib import Path

ROOT_PATH = Path(__file__).parents[3].absolute()

CODE_PATH = ROOT_PATH / "code" # current directory for code
DATA_PATH = ROOT_PATH / "data" # directory for all the csv
ORIG_PETS_PATH = DATA_PATH / "pets_prepared.csv" # the juicy stuff
CLEAN_PETS_PATH = DATA_PATH / "pets_clean.csv" # cleaned csv
INFERRED_PETS_PATH = DATA_PATH / "pets_inferred.csv" # csv with additional columns
DUMMY_PETS_PATH = DATA_PATH / "dummy.csv" # testing data

"""
# CLEAN_FUR_PETS_PATH = DATA_PATH / "pets_clean_fur.csv" # cleaned csv with "correct" fur length
# PROCESSED_PETS_PATH = DATA_PATH / "pets_processed.csv" # processed csv
# PROCESSED_FUR_PETS_PATH = DATA_PATH / "pets_processed_fur.csv" # processed csv with "correct" fur
# AI_PETS_PATH = DATA_PATH / "pets_ai.csv" # csv used to train model
# AI_FUR_PETS_PATH = DATA_PATH / "pets_ai_fur.csv" # csv used to train model with "correct" fur
# DESC_PETS_PATH = DATA_PATH / "pets_desc.csv"
# INFERRED_FUR_PETS_PATH = DATA_PATH / "pets_inferred_fur.csv"
"""

BREED_LABELS_PATH = DATA_PATH / "breed_labels.csv"
COLOR_LABELS_PATH = DATA_PATH / "color_labels.csv"
STATE_LABELS_PATH = DATA_PATH / "state_labels.csv"


SAVED_MODEL_PATH = CODE_PATH / "saved_model"

SKMODEL_PATH = SAVED_MODEL_PATH / "skmodel.pkl"
SKMODEL_SPEED_PATH = SAVED_MODEL_PATH / "skmodel_speed.pkl"
SKMODEL_REGRS_PATH = SAVED_MODEL_PATH / "skmodel_regrs.pkl"

SKPREPROCESS_PATH = SAVED_MODEL_PATH / "skpre.pkl"
TFMODEL_PATH = SAVED_MODEL_PATH / "tfmodel.keras"
SKPREPROCESS_SPEED_PATH = SAVED_MODEL_PATH / "skpre_speed.pkl"
TFMODEL_SPEED_PATH = SAVED_MODEL_PATH / "tfmodel_speed.keras"
SKPREPROCESS_REGRS_PATH = SAVED_MODEL_PATH / "skpre_regrs.pkl"
TFMODEL_REGRS_PATH = SAVED_MODEL_PATH / "tfmodel_regrs.keras"