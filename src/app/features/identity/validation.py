import re
from typing import Annotated

from pydantic import AfterValidator, Field, SecretStr

_PASSWORD_PATTERN = re.compile(r"(?=.*[^\W\d_])(?=.*\d)[^\r\n]+")


def _validate_password(password: SecretStr) -> SecretStr:
    """Checks for a letter and a digit without trimming spaces."""
    if not _PASSWORD_PATTERN.fullmatch(password.get_secret_value()):
        raise ValueError(
            "Password must contain a letter and a digit, with no line breaks"
        )
    return password


NewPassword = Annotated[
    SecretStr,
    Field(
        min_length=8,
        description=(
            "At least 8 characters, a letter and a digit. No line breaks."
        ),
    ),
    AfterValidator(_validate_password),
]
