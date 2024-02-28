import typing as t

from .exceptions import OobAction, NotFoundAction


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