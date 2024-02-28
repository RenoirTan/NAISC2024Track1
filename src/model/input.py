from dataclasses import dataclass

import pandas as pd

from src.dataprep.bins import (
    get_age_bin,
    get_quantity_bin,
    get_fee_bin,
    get_video_amt_bin,
    get_photo_amt_bin,
)
from src.dataprep.labels import BREED_NAME_TO_ID
from src.dataprep.mappings import (
    get_type_id,
    get_breed_id,
    get_color_id,
    get_state_id,
    get_gender_id,
    get_maturity_size_id,
    get_fur_length_id,
    get_vaccinated_id,
    get_dewormed_id,
    get_sterilized_id,
    get_health_id
)


@dataclass
class Pet:
    type: int | str
    age: int
    breed1: int | str
    gender: int | str
    color1: int | str
    maturity_size: int | str
    fur_length: int | str
    vaccinated: int | str
    dewormed: int | str
    sterilized: int | str
    health: int | str
    quantity: int
    fee: int
    state: int | str
    video_amt: int
    photo_amt: int
    breed_pure: bool | str
    color_amt: int
    name_or_no: bool | str
    
    breed2: int | str = 0
    color2: int | str = 0
    color3: int | str = 0
    
    def type_id(self) -> str:
        return get_type_id(self.type)
    
    def age_bin(self) -> str:
        return get_age_bin(self.age)
    
    def breed1_id(self) -> int:
        return get_breed_id(self.breed1)
    
    def breed2_id(self) -> int:
        return get_breed_id(self.breed2)
    
    def gender_id(self) -> int:
        return get_gender_id(self.gender)
    
    def color1_id(self) -> int:
        return get_color_id(self.color1)
    
    def color2_id(self) -> int:
        return get_color_id(self.color2)
    
    def color3_id(self) -> int:
        return get_color_id(self.color3)
    
    def maturity_size_id(self) -> int:
        return get_maturity_size_id(self.maturity_size)
    
    def fur_length_id(self) -> int:
        return get_fur_length_id(self.fur_length)
    
    def vaccinated_id(self) -> int:
        return get_vaccinated_id(self.vaccinated)
    
    def dewormed_id(self) -> int:
        return get_dewormed_id(self.dewormed)
    
    def sterilized_id(self) -> int:
        return get_sterilized_id(self.sterilized)
    
    def health_id(self) -> int:
        return get_health_id(self.health)
    
    def quantity_bin(self) -> int:
        return get_quantity_bin(self.quantity)
    
    def fee_bin(self) -> int:
        return get_fee_bin(self.fee)
    
    def state_id(self) -> int:
        return get_state_id(self.state)
    
    def video_amt_bin(self) -> int:
        return get_video_amt_bin(self.video_amt)
    
    def photo_amt_bin(self) -> int:
        return get_photo_amt_bin(self.photo_amt)
    
    def breed_pure_id(self) -> str:
        if type(self.breed_pure) == bool:
            return "Y" if self.breed_pure else "N"
        else:
            return self.breed_pure
    
    def name_or_no_id(self) -> str:
        if type(self.name_or_no) == bool:
            return "Y" if self.name_or_no else "N"
        else:
            return self.name_or_no

    def to_df(self) -> pd.DataFrame:
        return pd.DataFrame({
            "Type": [self.type],
            "AgeBins": [self.age_bin()],
            "Breed1": [self.breed1_id()],
            "Gender": [self.gender_id()],
            "Color1": [self.color1_id()],
            "MaturitySize": [self.maturity_size_id()],
            "FurLength": [self.fur_length_id()],
            "Vaccinated": [self.vaccinated_id()],
            "Dewormed": [self.dewormed_id()],
            "Sterilized": [self.sterilized_id()],
            "Health": [self.health_id()],
            "QuantityBins": [self.quantity_bin()],
            "FeeBins": [self.fee_bin()],
            "State": [self.state_id()],
            "VideoAmtBins": [self.video_amt_bin()],
            "PhotoAmtBins": [self.photo_amt_bin()],
            "BreedPure": [self.breed_pure_id()],
            "ColorAmt": [self.color_amt],
            "NameorNO": [self.name_or_no_id()],
        })