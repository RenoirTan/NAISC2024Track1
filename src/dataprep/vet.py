"""
All the functions here find discrepancies between columns and try to resolve
them.
"""


import typing as t

import pandas as pd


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
    
    return list(filter(lambda i: not ok(i), pets_df.index))