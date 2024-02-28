from dataclasses import dataclass

import pandas as pd

from src.dataprep.mappings import (
    get_age_bin,
    get_quantity_bin,
    get_fee_bin,
    get_video_amt_bin,
    get_photo_amt_bin
)


@dataclass
class Pet:
    type: int
    age: int
    breed: int
    gender: int
    color: int
    maturity_size: int
    fur_length: int
    vaccinated: int
    dewormed: int
    sterilized: int
    health: int
    quantity: int
    fee: int
    state: int
    video_amt: int
    photo_amt: int
    breed_pure: bool
    color_amt: int
    name_or_no: bool

    def to_df(self) -> pd.DataFrame:
        return pd.DataFrame({
            "Type": [self.type],
            "AgeBins": [get_age_bin(self.age, oob_action="closest")],
            "Breed1": [self.breed],
            "Gender": [self.gender],
            "Color1": [self.color],
            "MaturitySize": [self.maturity_size],
            "FurLength": [self.fur_length],
            "Vaccinated": [self.vaccinated],
            "Dewormed": [self.dewormed],
            "Sterilized": [self.sterilized],
            "Health": [self.health],
            "QuantityBins": [get_quantity_bin(self.quantity, oob_action="closest")],
            "FeeBins": [get_fee_bin(self.fee, oob_action="closest")],
            "State": [self.state],
            "VideoAmtBins": [get_video_amt_bin(self.video_amt, oob_action="closest")],
            "PhotoAmtBins": [get_photo_amt_bin(self.photo_amt, oob_action="closest")],
            "BreedPure": ["Y" if self.breed_pure else "N"],
            "ColorAmt": [self.color_amt],
            "NameorNO": ["Y" if self.name_or_no else "N"],
        })