"""
All the functions here find discrepancies between columns and try to resolve
them.
"""


import math
import re
import typing as t

import pandas as pd


def is_none(value: t.Any) -> bool:
    return value is None or (type(value) == float and math.isnan(value))


def any_none(vars: t.Iterable[t.Any]) -> bool:
    return any(map(lambda var: is_none(var), vars))


def bad_indices(pets_df: pd.DataFrame, ok: t.Callable[[str], bool]) -> t.List[str]:
    return list(filter(lambda i: not ok(i), pets_df.index))


AGE_BINS = [
    "[  0,  2)",
    "2",
    "[  3,  6)",
    "[  6, 12)",
    "[ 12, 24)",
    "[ 24, 60)",
    "[ 60,255]"
]
def vet_age(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        age = pets_df["Age"][i]
        age_name = pets_df["AgeBins"][i]
        if any_none([age, age_name]):
            return False
        if 0 <= age < 2:
            return age_name == "[  0,  2)"
        elif age == 2:
            return age_name == "2",
        elif 3 <= age < 6:
            return age_name == "[  3,  6)"
        elif 6 <= age < 12:
            return age_name == "[  6, 12)"
        elif 12 <= age < 24:
            return age_name == "[ 12, 24)"
        elif 24 <= age < 60:
            return age_name == "[ 24, 60)"
        elif 60 <= age <= 255:
            return age_name == "[ 60,255]"
        return False
    return bad_indices(pets_df, ok)


FEE_BINS = ["0", "[   1, 100)", "[ 100, 200)", "[ 200,3000]"]
def vet_fee(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        fee = pets_df["Fee"][i]
        fee_bins = pets_df["FeeBins"][i]
        if any_none([fee, fee_bins]):
            return False
        if fee == 0:
            return fee_bins == "0"
        elif 1 <= fee < 100:
            return fee_bins == "[   1, 100)"
        elif 100 <= fee < 200:
            return fee_bins == "[ 100, 200)"
        elif 200 <= fee <= 3000:
            return fee_bins == "[ 200,3000]"
        return False
    return bad_indices(pets_df, ok)


BREED_BINS = {307, 266, 265, 299, 264, 292}
def vet_breed(
    pets_df: pd.DataFrame,
    breed_id_to_name: t.Dict[int, t.Tuple[str, int]],
    breed_name_to_id: t.Dict[str, t.Tuple[int, int]]
) -> t.List[t.Tuple[str, t.List[str]]]:
    breed_ids = set(breed_id_to_name.keys())
    breed_names = set(breed_name_to_id.keys())
    def problems(i: str) -> t.List[str]:
        pet_id = i
        breed1 = pets_df["Breed1"][i]
        breed2 = pets_df["Breed2"][i]
        type = pets_df["Type"][i]
        type_name = pets_df["TypeName"][i]
        breed_bins = pets_df["BreedBins"][i]
        breed_pure = pets_df["BreedPure"][i]
        breed_name = pets_df["BreedName"][i]
        breed_bins_name = pets_df["BreedBinsName"][i]
        probs = []
        if any_none(
            [breed1, breed2, type, type_name, breed_bins, breed_pure, breed_name, breed_bins_name]
        ):
            probs.append("none")
        # Make sure type is 1 (dog) or 2 (cat)
        if not (type == 1 or type == 2):
            probs.append("type")
        # Make sure that type name matches type
        if "type" not in probs and [None, "Dog", "Cat"][type] != type_name:
            probs.append("type name")
        if not (breed_pure == "Y" or breed_pure == "N"):
            probs.append("pure invalid")
        # Check if breed is in list of breeds
        if breed1 not in breed_ids:
            probs.append("breed1")
        # Check if breed purity matches breed ids
        """
        if not (
            ((breed2 == 0 or breed1 == breed2) and breed_pure == "Y") or
            # catches cases where pet may be mixed but where breed2 is set to 0 to indicate unsure,
            # obviously, this is not what we want so i commented it out
            (breed2 == 0 and breed_pure == "N")
        ):
        """
        if (
            # If breed1 != breed2, breed_pure must be "N"
            ((not (breed2 == 0 or breed1 == breed2)) and breed_pure == "Y") or
            # If breed1 is 307 (Mixed Breed), breed_pure must "N"
            (breed1 == 307 and breed_pure == "Y")
        ):
            probs.append("breed pure")
        # Make sure type and breed matches
        if "breed1" not in probs and breed1 != 307 and breed_id_to_name[breed1][1] != type:
            probs.append("breed type")
        # Make sure breed bins are correct
        if breed1 in BREED_BINS:
            if str(breed1) != breed_bins:
                probs.append("breed bins")
            if "breed1" not in probs and breed_id_to_name[breed1][0] != breed_bins_name:
                probs.append("breed bins name")
        elif breed_bins != "Others" or breed_bins_name != "Others":
            probs.append("breed others")
        # Make sure breed name matches
        if "breed1" not in probs and breed_id_to_name[breed1][0] != breed_name:
            probs.append("breed name")
        return probs
    bad = []
    for i in pets_df.index:
        probs = problems(i)
        if len(probs) >= 1:
            bad.append((i, probs))
    return bad


def vet_gender(pets_df: pd.DataFrame) -> t.List[str]:
    """
    Get a list of pets with invalid gender values.
    """
    
    def ok(i: str) -> bool:
        gender = pets_df["Gender"][i]
        gender_name = pets_df["GenderName"][i]
        return (
            1 <= gender <= 3 and
            [None, "Male", "Female", "Mixed"][gender] == gender_name
        )
    
    return bad_indices(pets_df, ok)


def vet_state(
    pets_df: pd.DataFrame,
    state_id_to_name: t.Dict[int, str],
    state_name_to_id: t.Dict[str, int]
) -> t.List[str]:
    state_ids = set(state_id_to_name.keys())
    SPECIAL_STATES = {41326, 41401, 41327, 41336, 41330, 41332}
    def ok(i: str) -> bool:
        state = pets_df["State"][i]
        state_name = pets_df["StateName"][i]
        state_bins = pets_df["StateBins"][i]
        state_bins_name = pets_df["StateBinsName"][i]
        if any_none([state, state_name, state_bins, state_bins_name]):
            return False
        if state not in state_ids or state_id_to_name[state] != state_name:
            return False
        if state in SPECIAL_STATES and (str(state) != state_bins or state_name != state_bins_name):
            return False
        elif state not in SPECIAL_STATES and (state_bins != "Others" or state_bins_name != "Others"):
            return False
        return True
    return bad_indices(pets_df, ok)


VIDEO_BINS = ["0", "1", ">=2"]
def vet_video(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        video_amt = pets_df["VideoAmt"][i]
        video_amt_bins = pets_df["VideoAmtBins"][i]
        if any_none([video_amt, video_amt_bins]):
            return False
        if video_amt < 0:
            return False
        elif video_amt == 0:
            return video_amt_bins == "0"
        elif video_amt == 1:
            return video_amt_bins == "1"
        else:
            return video_amt_bins == ">=2"
    return bad_indices(pets_df, ok)


PHOTO_BINS = ["0", "1", "2", "3", "4", "5", ">=6"]
def vet_photo(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        photo_amt = pets_df["PhotoAmt"][i]
        photo_amt_bins = pets_df["PhotoAmtBins"][i]
        if any_none([photo_amt, photo_amt_bins]):
            return False
        if photo_amt < 0:
            return False
        elif 0 <= photo_amt <= 5:
            return str(photo_amt) == photo_amt_bins
        else:
            return photo_amt_bins == ">=6"
    return bad_indices(pets_df, ok)


QUANTITY_BINS = ["1", "2", "3", "4", "5", ">=6"]
def vet_quantity(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        quantity = pets_df["Quantity"][i]
        quantity_bins = pets_df["QuantityBins"][i]
        if any_none([quantity, quantity_bins]):
            return False
        if quantity <= 0:
            return False
        elif 1 <= quantity <= 5:
            return str(quantity) == quantity_bins
        else:
            return quantity_bins == ">=6"
    return bad_indices(pets_df, ok)


def vet_adopted(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        adopted = pets_df["Adopted"][i]
        adopted_speed = pets_df["AdoptionSpeed"][i]
        adopted_name = pets_df["AdoptedName"][i]
        if any_none([adopted, adopted_speed, adopted_name]):
            return False
        if adopted == 1: # not adopted
            return 0 <= adopted_speed <= 3 and adopted_name == "Y"
        elif adopted == 0:
            return adopted_speed == 4 and adopted_name == "N"
        else:
            return False
    return bad_indices(pets_df, ok)


def vet_color(
    pets_df: pd.DataFrame,
    color_id_to_name: t.Dict[int, str],
    color_name_to_id: t.Dict[str, int]
) -> t.List[str]:
    color_ids = set(color_id_to_name.keys())
    def ok(i: str) -> bool:
        color1 = pets_df["Color1"][i]
        color2 = pets_df["Color2"][i]
        color3 = pets_df["Color3"][i]
        color_amt = pets_df["ColorAmt"][i]
        color_name = pets_df["ColorName"][i]
        if any_none([color1, color2, color3, color_amt, color_name]):
            return False
        if (
            color1 not in color_ids or
            (color2 != 0 and color2 not in color_ids) or
            (color3 != 0 and color3 not in color_ids)
        ):
            return False
        if color2 == 0 and color3 == 0:
            actual_amt = 1
        elif color2 != 0 and color3 == 0:
            actual_amt = 2
        elif color2 != 0 and color3 != 0:
            actual_amt = 3
        else:
            return False
        if (color1 == color2) or (color1 == color3) or (color2 == color3 != 0):
            return False
        if actual_amt != color_amt:
            return False
        return True
    return bad_indices(pets_df, ok)


def named_classes_vetter(
    names: t.List[str | None],
    simple_col: str,
    name_col: str
) -> t.Callable[[pd.DataFrame], t.List[str]]:
    """
    Create a vetting function that makes sure that, for each row,
    the value of the column named `simple_col` matches the value of the column
    named `name_col`.
    
    The vetting function returns a list of indices of rows that have
    discrepancies in them.
    
    `names` is a list of values that the column `name_col` can
    take. The vetting function assumes that the values of `simple_col` are
    integers and can be used to index `names`. If the first (index 0) item of
    `names` is `None`, the vetting function will flag a row whose `simple_col`
    column has a value of 0.
    
    Example
    -------
    
    ```
    HEALTH_NAMES = ["Not Specified", "Healthy", "Minor Injury", "Serious Injury"]
    vet_health = named_classes_vetter(HEALTH_NAMES, "Health", "HealthName")
    bad_ids = vet_health(pets_df)
    ```
    
    In this example, vet_health is a function that finds all rows whose "Health"
    columns do not match the "HealthName" column and returns their indices.
    "Health" can take on values 0, 1, 2, 3, corresponding to "Not Specified",
    "Healthy", "Minor Injury", "Serious Injury" respectively. If the row with
    index "abcdef" has "Health" `1` but "HealthName" `Helathy` (typo
    intentional), then "abcdef" will appear in the `bad_ids` list.
    
    ```
    VACCINATED_NAMES = [None, "Yes", "No", "Not Sure"]
    vet_vaccinated = named_classes_vetter(VACCINATED_NAMES, "Vaccinated", "VaccinatedName")
    bad_ids = vet_vaccinated(pets_df)
    ```
    
    You can set the first (index 0) item of `names` to `None`. If so,
    `vet_vaccinated` will make sure that the column "Vaccinated" cannot have a
    value of `0`.
    
    Parameters
    ----------
    named: list of str or None
        Values that the column `name_col` can take. The order of the values in
        `named` must be such that the value of the column `simple_col` can map
        to `name_col` using list indexing.
        
    simple_col: str
        Name of the column that takes on an integer value.
    
    name_col: str
        Name of the column that takes on a string value.
    
    Returns
    -------
    Callable[pd.DataFrame] -> List[str]
        A vetting function that finds the ids of mismatching rows and compiles
        them into a list.
    
    Raises
    ------
    ValueError
        If `names` is empty.
    """
    
    if len(names) <= 0:
        raise ValueError("names cannot be empty")
    upper = len(names) - 1
    lower = 1 if names[0] is None else 0
    
    def vet_named_classes(pets_df: pd.DataFrame) -> t.List[str]:
        def ok(i: str) -> bool:
            simple = pets_df[simple_col][i]
            name = pets_df[name_col][i]
            if any_none([simple, name]):
                return False
            if lower <= simple <= upper:
                return names[simple] == name
            else:
                return False
        return bad_indices(pets_df, ok)
    
    return vet_named_classes


MATURITY_SIZE_NAMES = ["Not Specified", "Small", "Medium", "Large", "Extra Large"]
vet_maturity_size = named_classes_vetter(MATURITY_SIZE_NAMES, "MaturitySize", "MaturitySizeName")


# The pdf is wrong! 1 is not "Short" it's "Small"!
FUR_LENGTH_NAMES = ["Not Specified", "Small", "Medium", "Long"]
vet_fur_length = named_classes_vetter(FUR_LENGTH_NAMES, "FurLength", "FurLengthName")


HEALTH_NAMES = ["Not Specified", "Healthy", "Minor Injury", "Serious Injury"]
vet_health = named_classes_vetter(HEALTH_NAMES, "Health", "HealthName")


VACCINATED_NAMES = [None, "Yes", "No", "Not Sure"]
vet_vaccinated = named_classes_vetter(VACCINATED_NAMES, "Vaccinated", "VaccinatedName")


DEWORMED_NAMES = [None, "Yes", "No", "Not Sure"]
vet_dewormed = named_classes_vetter(DEWORMED_NAMES, "Dewormed", "DewormedName")


STERILIZED_NAMES = [None, "Yes", "No", "Not Sure"]
vet_sterilized = named_classes_vetter(STERILIZED_NAMES, "Sterilized", "SterilizedName")


NO_NAME_REGEX = re.compile(r"no\s+name")
NONE_REGEX = re.compile(r"^none")
COUNT_PETS_REGEX = re.compile(r"^\d+") # check for names like "3 puppies need home"
def is_name(name: str) -> bool:
    """
    Check if `name` is an actual name, not like "2 cats". This is more of a
    heuristic than anything. Might bring in `nltk`.
    """
    if type(name) == str:
        name = name.lower()
    return not (
        is_none(name) or
        name == "nan" or
        NO_NAME_REGEX.match(name) is not None or
        COUNT_PETS_REGEX.match(name) is not None or
        NONE_REGEX.match(name) is not None
    )

def vet_names(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        name = str(pets_df["Name"][i])
        name_or_no = pets_df["NameorNO"][i]
        if name_or_no not in {"Y", "N"}:
            return False
        name_or_no = True if name_or_no == "Y" else False
        return is_name(name) == name_or_no
    return bad_indices(pets_df, ok)