"""
This module converts the *_labels.csv files into dictionaries so that they can
be used for data sanitisation later down the line.
"""


import typing as t

import pandas as pd


def create_breed_maps(
    breed_labels_df: pd.DataFrame
) -> t.Tuple[t.Dict[int, t.Tuple[str, int]], t.Dict[str, t.Tuple[int, int]]]:
    breed_id_to_name = {}
    breed_name_to_id = {}
    for i in breed_labels_df.index:
        breed_id = breed_labels_df["BreedID"][i]
        type_id = breed_labels_df["Type"][i]
        breed_name = breed_labels_df["BreedName"][i]
        breed_id_to_name[breed_id] = (breed_name, type_id)
        breed_name_to_id[breed_name] = (breed_id, type_id)
    return breed_id_to_name, breed_name_to_id


def create_color_maps(
    color_labels_df: pd.DataFrame
) -> t.Tuple[t.Dict[int, str], t.Dict[str, int]]:
    color_id_to_name = {}
    color_name_to_id = {}
    for i in color_labels_df.index:
        color_id = color_labels_df["ColorID"][i]
        color_name = color_labels_df["ColorName"][i]
        color_id_to_name[color_id] = color_name
        color_name_to_id[color_name] = color_id
    return color_id_to_name, color_name_to_id


def create_state_maps(
    state_labels_df: pd.DataFrame
) -> t.Tuple[t.Dict[int, str], t.Dict[str, int]]:
    state_id_to_name = {}
    state_name_to_id = {}
    for i in state_labels_df.index:
        state_id = state_labels_df["StateID"][i]
        state_name = state_labels_df["StateName"][i]
        state_id_to_name[state_id] = state_name
        state_name_to_id[state_name] = state_id
    return state_id_to_name, state_name_to_id


def create_color_mapper(color_id_to_name: t.Dict[int, str]) -> t.Callable[[int], str]:
    def mapper(color_id: int) -> str:
        return color_id_to_name[color_id]
    return mapper
