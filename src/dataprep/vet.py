"""
All the functions here find discrepancies between columns and try to resolve
them.

The functions beginning with "vet_" are known as vetting functions. These
functions search for discrepancies between columns and return a list of IDs of
pets with mismatching columns.
"""


import math
import re
import typing as t

import pandas as pd

from .bins import (
    get_age_bin,
    get_fee_bin,
    get_video_amt_bin,
    get_photo_amt_bin,
    get_quantity_bin,
)
from .labels import (
    BREED_ID_TO_NAME,
    breed_id_to_type,
    BREED_IDS,
    STATE_ID_TO_NAME,
    STATE_IDS,
    COLOR_ID_TO_NAME,
    COLOR_IDS,
)
from .mappings import (
    get_type_id,
    get_gender_name,
    get_adopted_id,
    get_adopted_from_speed,
    get_maturity_size_name,
    get_fur_length_name,
    get_health_name,
    get_vaccinated_name,
    get_dewormed_name,
    get_sterilized_name
)


def is_none(value: t.Any) -> bool:
    return value is None or (type(value) == float and math.isnan(value))


def any_none(vars: t.Iterable[t.Any]) -> bool:
    return any(map(lambda var: is_none(var), vars))


def bad_indices(pets_df: pd.DataFrame, ok: t.Callable[[str], bool]) -> t.List[str]:
    return list(filter(lambda i: not ok(i), pets_df.index))


def vet_age(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        age = pets_df["Age"][i]
        age_bins = pets_df["AgeBins"][i]
        if any_none([age, age_bins]):
            return False
        return age_bins == get_age_bin(age, oob_action="none")
    return bad_indices(pets_df, ok)


def vet_fee(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        fee = pets_df["Fee"][i]
        fee_bins = pets_df["FeeBins"][i]
        if any_none([fee, fee_bins]):
            return False
        return fee_bins == get_fee_bin(fee, oob_action="none")
    return bad_indices(pets_df, ok)


SPECIAL_BREEDS = {307, 266, 265, 299, 264, 292}
def vet_breed(
    pets_df: pd.DataFrame,
) -> t.List[t.Tuple[str, t.List[str]]]:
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
        if "type" not in probs and type != get_type_id(type_name, nf_action="none"):
            probs.append("type name")
        if not (breed_pure == "Y" or breed_pure == "N"):
            probs.append("pure invalid")
        # Check if breed is in list of breeds
        if breed1 not in BREED_IDS:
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
        if (
            "breed1" not in probs and
            breed1 != 307 and
            breed_id_to_type(breed1, nf_action="none") != type
        ):
            probs.append("breed type")
        # Make sure breed bins are correct
        if breed1 in SPECIAL_BREEDS:
            if str(breed1) != breed_bins:
                probs.append("breed bins")
            if "breed1" not in probs and BREED_ID_TO_NAME[breed1] != breed_bins_name:
                probs.append("breed bins name")
        elif breed_bins != "Others" or breed_bins_name != "Others":
            probs.append("breed others")
        # Make sure breed name matches
        if "breed1" not in probs and BREED_ID_TO_NAME[breed1] != breed_name:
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
            get_gender_name(gender, nf_action="none") == gender_name
        )
    
    return bad_indices(pets_df, ok)


SPECIAL_STATES = {41326, 41401, 41327, 41336, 41330, 41332}
def vet_state(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        state = pets_df["State"][i]
        state_name = pets_df["StateName"][i]
        state_bins = pets_df["StateBins"][i]
        state_bins_name = pets_df["StateBinsName"][i]
        if any_none([state, state_name, state_bins, state_bins_name]):
            return False
        if state not in STATE_IDS or STATE_ID_TO_NAME[state] != state_name:
            return False
        if state in SPECIAL_STATES and (str(state) != state_bins or state_name != state_bins_name):
            return False
        elif state not in SPECIAL_STATES and (state_bins != "Others" or state_bins_name != "Others"):
            return False
        return True
    return bad_indices(pets_df, ok)


def vet_video(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        video_amt = pets_df["VideoAmt"][i]
        video_amt_bins = pets_df["VideoAmtBins"][i]
        if any_none([video_amt, video_amt_bins]):
            return False
        return get_video_amt_bin(video_amt, oob_action="none") == video_amt_bins
    return bad_indices(pets_df, ok)


def vet_photo(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        photo_amt = pets_df["PhotoAmt"][i]
        photo_amt_bins = pets_df["PhotoAmtBins"][i]
        if any_none([photo_amt, photo_amt_bins]):
            return False
        return get_photo_amt_bin(photo_amt, oob_action="none") == photo_amt_bins
    return bad_indices(pets_df, ok)


def vet_quantity(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        quantity = pets_df["Quantity"][i]
        quantity_bins = pets_df["QuantityBins"][i]
        if any_none([quantity, quantity_bins]):
            return False
        return get_quantity_bin(quantity, oob_action="none") == quantity_bins
    return bad_indices(pets_df, ok)


def vet_adopted(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        adopted = pets_df["Adopted"][i]
        adopted_speed = pets_df["AdoptionSpeed"][i]
        adopted_name = pets_df["AdoptedName"][i]
        if any_none([adopted, adopted_speed, adopted_name]):
            return False
        return (
            get_adopted_id(adopted_name, nf_action="none") ==
            get_adopted_from_speed(adopted_speed, nf_action="none")
            != None
        )
    return bad_indices(pets_df, ok)


def vet_color(
    pets_df: pd.DataFrame
) -> t.List[str]:
    def ok(i: str) -> bool:
        color1 = pets_df["Color1"][i]
        color2 = pets_df["Color2"][i]
        color3 = pets_df["Color3"][i]
        color_amt = pets_df["ColorAmt"][i]
        color_name = pets_df["ColorName"][i]
        if any_none([color1, color2, color3, color_amt, color_name]):
            return False
        if (
            color1 not in COLOR_IDS or
            (color2 != 0 and color2 not in COLOR_IDS) or
            (color3 != 0 and color3 not in COLOR_IDS)
        ):
            return False
        if COLOR_ID_TO_NAME[color1] != color_name:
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


def create_name_id_vetter(
    id_to_name: t.Callable[[int], str],
    simple_col: str,
    name_col: str
) -> t.Callable[[pd.DataFrame], t.List[str]]:
    
    def vetter(pets_df: pd.DataFrame) -> t.List[str]:
        def ok(i: str) -> bool:
            simple = pets_df[simple_col][i]
            name = pets_df[name_col][i]
            if any_none([simple, name]):
                return False
            try:
                return id_to_name(simple) == name
            except:
                return False
        return bad_indices(pets_df, ok)
    
    return vetter


vet_maturity_size = create_name_id_vetter(
    get_maturity_size_name,
    "MaturitySize",
    "MaturitySizeName"
)

vet_fur_length = create_name_id_vetter(get_fur_length_name, "FurLength", "FurLengthName")

vet_health = create_name_id_vetter(get_health_name, "Health", "HealthName")

vet_vaccinated = create_name_id_vetter(get_vaccinated_name, "Vaccinated", "VaccinatedName")

vet_dewormed = create_name_id_vetter(get_dewormed_name, "Dewormed", "DewormedName")

vet_sterilized = create_name_id_vetter(get_sterilized_name, "Sterilized", "SterilizedName")

SHORT_HAIR_BREEDS = {104, 243, 251, 266, 268, 283}
MEDIUM_HAIR_BREEDS = {265}
LONG_HAIR_BREEDS = {264, 282}

def fur_category(breed: int) -> int:
    if breed in SHORT_HAIR_BREEDS:
        return 1
    elif breed in MEDIUM_HAIR_BREEDS:
        return 2
    elif breed in LONG_HAIR_BREEDS:
        return 3
    else:
        return 0

def expected_breed_fur(breed1: int, breed2: int, *, strict: bool = False) -> t.Set[int] | int:
    allowed = {0} # always allow not specified
    c1 = fur_category(breed1)
    c2 = fur_category(breed2)
    if c1 != 0:
        if strict:
            return c1
        allowed.add(c1)
    if c2 != 0:
        if strict:
            return c2
        allowed.add(c2)
    if c1 != 0 and c2 != 0:
        allowed.add((c1 + c2) // 2)
    if c1 == c2 == 0: # no restrictions at all
        allowed |= {1, 2, 3}
    if strict:
        return 0
    else:
        return allowed

def vet_breed_fur(pets_df: pd.DataFrame) -> t.List[t.Tuple[int, t.List[str]]]:
    def ok(i: str) -> bool:
        
        problems = []
        
        breed1 = pets_df["Breed1"][i]
        breed2 = pets_df["Breed2"][i]
        fur_length = pets_df["FurLength"][i]
        if any_none([breed1, breed2, fur_length]):
            problems.append("none")
        category1 = fur_category(breed1)
        category2 = fur_category(breed2)
        if "none" not in problems and category1 != 0 and category2 != 0 and category1 != category2:
            problems.append("category mismatch")
        if fur_length not in expected_breed_fur(breed1, breed2, strict=False):
            problems.append("fur length mismatch")
        return problems
    
    bad = []
    for i in pets_df.index:
        problems = ok(i)
        if len(problems) == 0:
            continue
        bad.append((i, problems))
    return bad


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