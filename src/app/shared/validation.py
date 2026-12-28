from typing import Annotated

from pydantic import BeforeValidator, Field, StringConstraints


def _strip_name(value: object) -> object:
    """Trims names before checking their length and contents."""
    return value.strip() if isinstance(value, str) else value


NonEmptyName = Annotated[
    str,
    StringConstraints(min_length=1, pattern=r"^[^\x00]*$"),
    BeforeValidator(_strip_name),
]

IntId = Annotated[int, Field(ge=1, le=2_147_483_647)]
StrictIntId = Annotated[IntId, Field(strict=True)]
