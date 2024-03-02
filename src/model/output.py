"""
Deal with output values.
"""


def closest_adoption_speed(raw: float) -> int:
    # 0 <= speed <= 4
    return max(0, min(round(raw), 4))