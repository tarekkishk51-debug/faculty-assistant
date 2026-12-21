from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Input(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")


class AskIn(Input):
    question: str = Field(min_length=3, max_length=500)


class RequestIn(Input):
    action: Literal["add", "drop"]
    course_code: str = Field(pattern=r"^[A-Z]{2,4}\d{3}$")
