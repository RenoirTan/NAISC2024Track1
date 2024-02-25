"""
All the functions here find discrepancies between columns and try to resolve
them.
"""


import typing as t

import pandas as pd


def bad_indices(pets_df: pd.DataFrame, ok: t.Callable[[int], bool]) -> t.List[int]:
    return list(filter(lambda i: not ok(i), pets_df.index))


def vet_age(pets_df: pd.DataFrame) -> t.List[int]:
    def ok(i: int) -> bool:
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


def vet_fee(pets_df: pd.DataFrame) -> t.List[int]:
    def ok(i: int) -> bool:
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
    return bad_indices(pets_df, ok)


def vet_gender(pets_df: pd.DataFrame) -> t.List[int]:
    """
    Get a list of pets with invalid gender values.
    """
    
    def ok(i: int) -> bool:
        gender = pets_df["Gender"][i]
        gender_name = pets_df["GenderName"][i]
        return (
            1 <= gender <= 3 and
            [None, "Male", "Female", "Mixed"][gender] == gender_name
        )
    
    return bad_indices(pets_df, ok)