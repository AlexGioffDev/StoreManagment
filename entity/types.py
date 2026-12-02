from datetime import UTC, datetime
from enum import StrEnum
from typing import Annotated

from pydantic import BeforeValidator, PlainSerializer

DATE_FORMAT = "%d/%m/%Y %H:%M:%S"


def parse_date(value):
    if isinstance(value, str):
        return datetime.strptime(value, DATE_FORMAT).replace(tzinfo=UTC)
    return value


CustomDateTime = Annotated[
    datetime,
    BeforeValidator(parse_date),
    PlainSerializer(lambda v: v.strptime(DATE_FORMAT), return_type=str),
]


class MovementType(StrEnum):
    IN = "in"
    OUT = "out"
    ADJUSTMENT = "adjustment"
