import pandas as pd


# https://stackoverflow.com/a/59433700
def calculate_proportions_within_groups(
    df: pd.DataFrame,
    group_col: str,
    value_col: str
) -> pd.DataFrame:
    """
    Calculate the ratio that each possible value in the column `value_col`
    occurs within each group specified by `group_col`. The sum of the ratios
    in each group is 1.
    
    Example
    -------
    
    ```
    ratios = calculate_proportions_within_groups(pets_df, "AgeBins", "AdoptedName")
    ```
    
    In this example, `"AgeBins"` is `group_col` and `"AdoptedName"` is
    `value_col`.
    We want to group all of the pets according to their age group. 
    Then, we want to count the number of occurrences of "Y" or "N" within each
    AgeBin.
    For example, the AgeBin "[  0,  2)" has 300 "Y" for "AdoptedName" and 200
    "N", the resulting data frame should show that for Age Bin "[  0,  2)", 0.6
    of the pets have "Y" for "AdoptedName" and 0.4 have "N".
    """
    data = df.groupby(group_col)[value_col]
    return data.value_counts(normalize=True).reset_index()


def sorted_count(df: pd.DataFrame, column: str, *, ascending: bool = True) -> pd.DataFrame:
    data = df.groupby(column)[column].value_counts().reset_index()
    return data.sort_values(by="count", ascending=ascending)