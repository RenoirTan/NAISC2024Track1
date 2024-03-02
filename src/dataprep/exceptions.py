"""
Actions to take when an unexpected event occurs.
"""


import typing as t


OobAction = t.Literal["closest", "error", "none"]
NotFoundAction = t.Literal["error", "none"]