"""
This module converts the *_labels.csv files into dictionaries so that they can
be used for data sanitisation later down the line.
"""


import typing as t

import pandas as pd


OobAction = t.Literal["closest", "error", "none"]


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


def get_age_bin(age: int, *, oob_action: OobAction = "error") -> str | None:
    if age < 0:
        if oob_action == "error":
            raise ValueError("age cannot be less than 0")
        elif oob_action == "none":
            return None
        else:
            return "[  0,  2)"
    elif 0 <= age < 2:
        return "[  0,  2)"
    elif age == 2:
        return "2"
    elif 3 <= age < 6:
        return "[  3,  6)"
    elif 6 <= age < 12:
        return "[  6, 12)"
    elif 12 <= age < 24:
        return "[ 12, 24)"
    elif 24 <= age < 60:
        return "[ 24, 60)"
    elif 60 <= age <= 255:
        return "[ 60,255]"
    elif oob_action == "error":
        raise ValueError("age cannot be more than 255")
    elif oob_action == "none":
        return None
    else:
        return "[ 60,255]"


def get_quantity_bin(quantity: int, *, oob_action: OobAction = "error") -> str | None:
    if quantity <= 0:
        if oob_action == "error":
            raise ValueError("quantity cannot be less than 1")
        elif oob_action == "none":
            return None
        else:
            return "1"
    elif 1 <= quantity <= 5:
        return str(quantity)
    else:
        return ">=6"


def get_fee_bin(fee: int, *, oob_action: OobAction = True) -> str:
    if fee < 0:
        if oob_action == "error":
            raise ValueError("fee cannot be less than 0")
        elif oob_action == "none":
            return None
        else:
            return "[  0,  2)"
    elif fee == 0:
        return "0"
    elif 1 <= fee < 100:
        return "[   1, 100)"
    elif 100 <= fee < 200:
        return "[ 100, 200)"
    elif 200 <= fee <= 3000:
        return "[ 200,3000]"
    elif oob_action == "error":
        raise ValueError("fee cannot be more than 3000")
    elif oob_action == "none":
        return None
    else:
        return "[ 200,3000]"


def get_video_amt_bin(amt: int, *, oob_action: OobAction = True) -> str:
    if amt < 0:
        if oob_action == "error":
            raise ValueError("amt cannot be less than 0")
        elif oob_action == "none":
            return None
        else:
            return "1"
    elif 0 <= amt <= 1:
        return str(amt)
    else:
        return ">=2"


def get_photo_amt_bin(amt: int, *, oob_action: OobAction = True) -> str:
    if amt < 0:
        if oob_action == "error":
            raise ValueError("amt cannot be less than 0")
        elif oob_action == "none":
            return None
        else:
            return "1"
    elif 0 <= amt <= 5:
        return str(amt)
    else:
        return ">=6"