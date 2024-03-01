from dataclasses import dataclass

import numpy as np
import pandas as pd

from src.dataprep.bins import (
    AGE_BINS,
    QUANTITY_BINS,
    FEE_BINS,
    VIDEO_BINS,
    PHOTO_BINS,
    get_breed_bin,
    get_description_length_bin,
    get_state_bin,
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
from src.dataprep.vet import expected_breed_fur
from src.dataprep.language import (
    detect_allowed_language,
    text_weighted_length,
    text_sentiment
)


def normalized_sentiment(raw: float) -> float:
    u = 0.201147
    s = 0.181669
    return (raw - u) / s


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
    description: str = ""
    description_length: int | None = None
    description_sentiment: float | None = None
    description_language: str | None = None
    
    def type_id(self) -> int | None:
        return get_type_id(self.type)
    
    def age_bin(self) -> str | None:
        return get_age_bin(self.age)
    
    def breed1_id(self) -> int | None:
        return get_breed_id(self.breed1)
    
    def breed1_bin(self) -> str | None:
        return get_breed_bin(self.breed1_id())
    
    def breed2_id(self) -> int | None:
        return get_breed_id(self.breed2)
    
    def breed2_bin(self) -> str | None:
        return get_breed_bin(self.breed2_id())
    
    def gender_id(self) -> int | None:
        return get_gender_id(self.gender)
    
    def color1_id(self) -> int | None:
        return get_color_id(self.color1)
    
    def color2_id(self) -> int | None:
        return get_color_id(self.color2)
    
    def color3_id(self) -> int | None:
        return get_color_id(self.color3)
    
    def maturity_size_id(self) -> int | None:
        return get_maturity_size_id(self.maturity_size)
    
    def fur_length_id(self) -> int | None:
        return get_fur_length_id(self.fur_length)
    
    def expected_fur_length_id(self) -> int | None:
        b1 = self.breed1_id() if self.breed1 != 0 else 0
        b2 = self.breed1_id() if self.breed2 != 0 else 0
        allowed = expected_breed_fur(b1, b2, strict=False)
        fur_length_id = self.fur_length_id()
        if fur_length_id not in allowed:
            return expected_breed_fur(b1, b2, strict=True)
        return fur_length_id
    
    def vaccinated_id(self) -> int | None:
        return get_vaccinated_id(self.vaccinated)
    
    def dewormed_id(self) -> int | None:
        return get_dewormed_id(self.dewormed)
    
    def sterilized_id(self) -> int | None:
        return get_sterilized_id(self.sterilized)
    
    def health_id(self) -> int | None:
        return get_health_id(self.health)
    
    def quantity_bin(self) -> str | None:
        return get_quantity_bin(self.quantity)
    
    def fee_bin(self) -> str | None:
        return get_fee_bin(self.fee)
    
    def state_id(self) -> int | None:
        return get_state_id(self.state)
    
    def state_bin(self) -> str | None:
        return get_state_bin(self.state_id())
    
    def video_amt_bin(self) -> str | None:
        return get_video_amt_bin(self.video_amt)
    
    def photo_amt_bin(self) -> str | None:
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
    
    def _desc_len(self) -> int:
        return (
            text_weighted_length(self.description)
            if self.description_length is None else self.description_length
        )
    
    def description_len(self) -> int:
        self.description_length = self._desc_len()
        return self.description_length
    
    def description_len_bin(self) -> str:
        return get_description_length_bin(self.description_len(), oob_action="closest")

    def _desc_sent(self) -> float:
        return (
            text_sentiment(self.description)
            if self.description_sentiment is None else self.description_sentiment
        )
        
    def sentiment(self) -> float:
        self.description_sentiment = self._desc_sent()
        return self.description_sentiment
    
    def _desc_lang(self) -> str:
        return (
            detect_allowed_language(self.description)
            if self.description_language is None else self.description_language
        )
    
    def language(self) -> str:
        self.description_language = self._desc_lang()
        return self.description_language
        
    @classmethod
    def from_pets_df(cls, pets_df: pd.DataFrame, i: str | int):
        description = pets_df.loc["Description"]
        if description is None:
            description = ""
        return cls(
            type=int(pets_df.loc[i, "Type"]),
            age=int(pets_df.loc[i, "Age"]),
            breed1=int(pets_df.loc[i, "Breed1"]),
            breed2=int(pets_df.loc[i, "Breed2"]),
            gender=int(pets_df.loc[i, "Gender"]),
            color1=int(pets_df.loc[i, "Color1"]),
            color2=int(pets_df.loc[i, "Color2"]),
            color3=int(pets_df.loc[i, "Color3"]),
            maturity_size=int(pets_df.loc[i, "MaturitySize"]),
            fur_length=int(pets_df.loc[i, "FurLength"]),
            vaccinated=int(pets_df.loc[i, "Vaccinated"]),
            dewormed=int(pets_df.loc[i, "Dewormed"]),
            sterilized=int(pets_df.loc[i, "Sterilized"]),
            health=int(pets_df.loc[i, "Health"]),
            quantity=int(pets_df.loc[i, "Quantity"]),
            fee=int(pets_df.loc[i, "Fee"]),
            state=int(pets_df.loc[i, "State"]),
            video_amt=int(pets_df.loc[i, "VideoAmt"]),
            photo_amt=int(pets_df.loc[i, "PhotoAmt"]),
            breed_pure=pets_df.loc[i, "BreedPure"],
            color_amt=int(pets_df.loc[i, "ColorAmt"]),
            name_or_no=pets_df.loc[i, "NameorNO"],
            description=description
        )
    
    """
    @classmethod
    def pets_df_to_array(cls, pets_df: pd.DataFrame):
        return list(cls.from_pets_df(pets_df, i).to_list() for i in pets_df.index)
    """

    def to_df(self) -> pd.DataFrame:
        return pd.DataFrame({
            "Type": [self.type],
            "Age": [self.age],
            "AgeBins": [self.age_bin()],
            "Breed1": [self.breed1_id()],
            "Gender": [self.gender_id()],
            "Color1": [self.color1_id()],
            "MaturitySize": [self.maturity_size_id()],
            "ExpectedFurLength": [self.expected_fur_length_id()],
            "FurLength": [self.fur_length_id()],
            "Vaccinated": [self.vaccinated_id()],
            "Dewormed": [self.dewormed_id()],
            "Sterilized": [self.sterilized_id()],
            "Health": [self.health_id()],
            "QuantityBins": [self.quantity_bin()],
            "FeeBins": [self.fee_bin()],
            "BreedBins": [self.breed1_bin()],
            "StateBins": [self.state_bin()],
            "State": [self.state_id()],
            "VideoAmtBins": [self.video_amt_bin()],
            "PhotoAmtBins": [self.photo_amt_bin()],
            "BreedPure": [self.breed_pure_id()],
            "ColorAmt": [self.color_amt],
            "NameorNO": [self.name_or_no_id()],
            "DescriptionLength": [self.description_len()],
            "DescriptionLengthBins": [self.description_len_bin()],
            "DescriptionSentiment": [self.sentiment()],
            "DescriptionSentimentNorm": [normalized_sentiment(self.sentiment())],
            "DescriptionPositive": [self.sentiment() > 0],
            "DescriptionLanguage": [self.language()]
        })
    
    """
    def to_list(self) -> np.ndarray:
        pet = [
            self.type_id(),
            AGE_BINS.index(self.age_bin()),
            self.breed1_id(),
            self.gender_id(),
            self.color1_id(),
            self.maturity_size_id(),
            self.fur_length_id(),
            self.vaccinated_id(),
            self.dewormed_id(),
            self.sterilized_id(),
            self.health_id(),
            QUANTITY_BINS.index(self.quantity_bin()),
            FEE_BINS.index(self.fee_bin()),
            self.state_id(),
            VIDEO_BINS.index(self.video_amt_bin()),
            PHOTO_BINS.index(self.photo_amt_bin()),
            int(self.breed_pure_id() == "Y"),
            self.color_amt,
            int(self.name_or_no_id() == "Y")
        ]
        return np.array(pet)
    """