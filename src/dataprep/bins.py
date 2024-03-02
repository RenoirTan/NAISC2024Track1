"""
Convert values to to bins.
"""


from .labels import BREED_IDS, STATE_IDS
from .exceptions import OobAction, NotFoundAction

SPECIAL_BREEDS = {307, 266, 265, 299, 264, 292}

def get_breed_bin(breed: int, *, nf_action: NotFoundAction = "error") -> str | None:
    if breed not in BREED_IDS:
        if nf_action == "error":
            raise ValueError(f"invalid breed id: {breed}")
        else:
            return None
    if breed in SPECIAL_BREEDS:
        return str(breed)
    else:
        return "Others"

SPECIAL_STATES = {41326, 41401, 41327, 41336, 41330, 41332}

def get_state_bin(state: int, *, nf_action: NotFoundAction = "error") -> str | None:
    if state not in STATE_IDS:
        if nf_action == "error":
            raise ValueError(f"invalid state id: {state}")
        else:
            return None
    if state in SPECIAL_STATES:
        return str(state)
    else:
        return "Others"

AGE_BINS = [
    "[  0,  2)",
    "2",
    "[  3,  6)",
    "[  6, 12)",
    "[ 12, 24)",
    "[ 24, 60)",
    "[ 60,255]"
]

FEE_BINS = ["0", "[   1, 100)", "[ 100, 200)", "[ 200,3000]"]

VIDEO_BINS = ["0", "1", ">=2"]

PHOTO_BINS = ["0", "1", "2", "3", "4", "5", ">=6"]

QUANTITY_BINS = ["1", "2", "3", "4", "5", ">=6"]

DESCRIPTION_LENGTH_BINS = ["0", "[1, 120)", "[120, 240)", "[240, 480)", ">=480"]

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


def get_fee_bin(fee: int, *, oob_action: OobAction = "error") -> str:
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


def get_video_amt_bin(amt: int, *, oob_action: OobAction = "error") -> str:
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


def get_photo_amt_bin(amt: int, *, oob_action: OobAction = "error") -> str:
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


def get_description_length_bin(length: int, *, oob_action: OobAction = "error") -> str:
    if length < 0:
        if oob_action == "error":
            raise ValueError("length cannot be less than 0")
        elif oob_action == "none":
            return None
        else:
            return "0"
    elif length == 0:
        return "0"
    elif 1 <= length < 120:
        return "[1, 120)"
    elif 120 <= length < 240:
        return "[120, 240)"
    elif 240 <= length < 480:
        return "[240, 480)"
    else:
        return ">=480"
    

ALLOWED_LANGS = {"un", "English", "Chinese", "Malay", "Tamil"}