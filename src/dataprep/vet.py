"""
All the functions here find discrepancies between columns and try to resolve
them.
"""


import typing as t

import pandas as pd


def any_none(vars: t.Iterable[t.Any]) -> bool:
    return any(map(lambda var: var is None, vars))


def bad_indices(pets_df: pd.DataFrame, ok: t.Callable[[str], bool]) -> t.List[str]:
    return list(filter(lambda i: not ok(i), pets_df.index))


def vet_age(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        age = pets_df["Age"][i]
        age_name = pets_df["AgeBins"][i]
        if age is None or age_name is None:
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


def vet_fee(pets_df: pd.DataFrame) -> t.List[str]:
    def ok(i: str) -> bool:
        fee = pets_df["Fee"][i]
        fee_bins = pets_df["FeeBins"][i]
        if fee is None or fee_bins is None:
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
        if (not (breed2 == 0 or breed1 == breed2)) and breed_pure == "Y":
            probs.append("breed pure")
        # Make sure type and breed matches
        if "breed1" not in probs and breed1 != 307 and breed_id_to_name[breed1][1] != type:
            probs.append("breed type")
        # Make sure breed bins are correct
        if breed1 in {307, 266, 265, 299, 264, 292}:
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