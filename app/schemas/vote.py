from pydantic import BaseModel, field_validator

class VoteIn(BaseModel):
    direction: int

    @field_validator("direction")
    @classmethod
    def direction_must_be_valid(cls, v):
        if v not in (1, -1):
            raise ValueError("direction must be 1 or -1")
        return v