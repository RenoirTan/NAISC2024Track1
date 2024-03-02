"""
This module contains mappings between the values of 2 columns. In addition, some
functions here can be used to convert *_labels.csv files into dictionaries for
later use.
"""


import typing as t

import pandas as pd

from .exceptions import NotFoundAction

from .labels import (
    BREED_IDS,
    BREED_NAME_TO_ID,
    COLOR_IDS,
    COLOR_NAME_TO_ID,
    STATE_IDS,
    STATE_NAME_TO_ID
)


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


# t.Tuple[t.Callable[[int], str | None], t.Callable[[str], int | None
def create_mapper(names: t.List[str | None]):
    """
    Create a mapper between a set of integers to a set of strings as well as its
    inverse. Any integer which indexes a `None` value in `names` will be treated
    as invalid value by the generated mapping functions.
    
    Example
    -------
    
    For example, if names is
    `[None, "Healthy", "Minor Injury", "Serious Injury"]`,
    the numbers 1, 2 and 3 will correspond with "Healthy", "Minor Injury" and
    "Serious Injury" respectively. When passed into `create_mapper` like so:
    
    ```
    names = [None, "Healthy", "Minor Injury", "Serious Injury"]
    health_id_to_name, health_name_to_id = create_mapper(names)
    ```
    
    `health_id_to_name` can be used to convert 1 to "Healthy". However, if you
    called health_id_to_name(0), a ValueError will be raised.
    
    Similarly, passing "Healthy" `health_name_to_id` gives you a value of 1,
    but passing "xX_Gibberish9000_Xx" will give you a ValueError.
    """
    
    mapped = {name: index for index, name in enumerate(names) if name is not None}
    valid_ids = set(mapped.values())
    
    def id_to_name(id: int, *, nf_action: NotFoundAction = "error") -> str | None:
        if len(names) <= id or names[id] is None:
            if nf_action == "error":
                raise ValueError(f"invalid id: {id}")
            else:
                return None
        else:
            return names[id]
    
    def name_to_id(name: str | int, *, nf_action: NotFoundAction = "error") -> int | None:
        if type(name) == int:
            id = name
            if id in valid_ids:
                return id
            elif nf_action == "error":
                raise ValueError(f"invalid id: {id}")
            else:
                return None
        
        id = mapped.get(name, None)
        if id is None:
            if nf_action == "error":
                raise ValueError(f"invalid name: {name}")
            else:
                return None
        else:
            return id
    
    return id_to_name, name_to_id


def get_breed_id(name: str | int, *, nf_action: NotFoundAction = "error") -> int | None:
    if type(name) == int:
        id = name
        if id in BREED_IDS:
            return id
        elif nf_action == "error":
            raise ValueError(f"invalid breed id: {id}")
        else:
            return None
    
    id = BREED_NAME_TO_ID.get(name, None)
    if id is None and nf_action == "error":
        raise ValueError(f"invalid breed name: {name}")
    return id


def get_color_id(name: str | int, *, nf_action: NotFoundAction = "error") -> int | None:
    if type(name) == int:
        id = name
        if id in COLOR_IDS:
            return id
        elif nf_action == "error":
            raise ValueError(f"invalid color id: {id}")
        else:
            return None
    
    id = COLOR_NAME_TO_ID.get(name, None)
    if id is None and nf_action == "error":
        raise ValueError(f"invalid color name: {name}")
    return id


def get_state_id(name: str | int, *, nf_action: NotFoundAction = "error") -> int | None:
    if type(name) == int:
        id = name
        if id in STATE_IDS:
            return id
        elif nf_action == "error":
            raise ValueError(f"invalid state id: {id}")
        else:
            return None
    
    id = STATE_NAME_TO_ID.get(name, None)
    if id is None and nf_action == "error":
        raise ValueError(f"invalid state name: {name}")
    return id


get_type_name, get_type_id = create_mapper([None, "Dog", "Cat"])

get_gender_name, get_gender_id = create_mapper([None, "Male", "Female", "Mixed"])

get_adopted_name, get_adopted_id = create_mapper(["N", "Y"])

def get_adopted_from_speed(speed: int, *, nf_action: NotFoundAction = "error") -> int | None:
    if 0 <= speed <= 3:
        return 1
    elif speed == 4:
        return 0
    elif nf_action == "error":
        raise ValueError(f"invalid speed: {speed}")
    else:
        return None

MATURITY_SIZE_NAMES = ["Not Specified", "Small", "Medium", "Large", "Extra Large"]
get_maturity_size_name, get_maturity_size_id = create_mapper(MATURITY_SIZE_NAMES)

# The pdf is wrong! 1 is not "Short" it's "Small"!
# In the csv, 
FUR_LENGTH_NAMES = ["Not Specified", "Short", "Medium", "Long"]
get_fur_length_name, get_fur_length_id = create_mapper(FUR_LENGTH_NAMES)

HEALTH_NAMES = ["Not Specified", "Healthy", "Minor Injury", "Serious Injury"]
get_health_name, get_health_id = create_mapper(HEALTH_NAMES)

VACCINATED_NAMES = [None, "Yes", "No", "Not Sure"]
get_vaccinated_name, get_vaccinated_id = create_mapper(VACCINATED_NAMES)

DEWORMED_NAMES = [None, "Yes", "No", "Not Sure"]
get_dewormed_name, get_dewormed_id = create_mapper(DEWORMED_NAMES)

STERILIZED_NAMES = [None, "Yes", "No", "Not Sure"]
get_sterilized_name, get_sterilized_id = create_mapper(STERILIZED_NAMES)