import re
from typing import Optional, Union

from .cpf_error import CPFError

_NON_DIGITS_RE = re.compile(r"[^\d]")
_INVALID_CPFS = {
    "00000000000",
    "11111111111",
    "22222222222",
    "33333333333",
    "44444444444",
    "55555555555",
    "66666666666",
    "77777777777",
    "88888888888",
    "99999999999",
}

def clean_cpf(value: Union[str, int, None]) -> str:
    if value is None:
        return ""
    return _NON_DIGITS_RE.sub("", str(value).strip())

def format_cpf(cleaned: str) -> str:
    if len(cleaned) == 11 and cleaned.isdigit():
        return f"{cleaned[:3]}.{cleaned[3:6]}.{cleaned[6:9]}-{cleaned[9:]}"
    return cleaned

def _calc_digit(cleaned: str, length: int) -> int:
    total = sum(int(cleaned[i]) * (length + 1 - i) for i in range(length))
    d = (total * 10) % 11
    return d if d < 10 else 0

class CPFValidator:
    def __init__(self, value: Union[str, int, None]):
        self.original_input: str = "" if value is None else str(value)
        self.cpf: str = clean_cpf(value)
        self.error: Optional[CPFError] = None
        self.is_valid: bool = self._validate()

    def _validate(self) -> bool:
        if self.original_input.strip() == "" and self.cpf == "":
            self.error = CPFError.empty
            return False

        if re.search(r"[A-Za-z]", self.original_input):
            self.error = CPFError.non_digits_chars
            return False

        if not (len(self.cpf) == 11 and self.cpf.isdigit()):
            self.error = CPFError.invalid_length
            return False

        if self.cpf in _INVALID_CPFS:
            self.error = CPFError.repeat_digits
            return False

        d1 = _calc_digit(self.cpf, 9)
        if d1 != int(self.cpf[9]):
            self.error = CPFError.invalid_check_digits
            return False

        d2 = _calc_digit(self.cpf, 10)
        if d2 != int(self.cpf[10]):
            self.error = CPFError.invalid_check_digits
            return False

        return True

    def __str__(self) -> str:
        if self.is_valid:
            return format_cpf(self.cpf)
        return f"CPF inválido ({self.error.value if self.error else 'UNKNOWN'}): {self.original_input}"

    def __repr__(self) -> str:
        return f"CPFValidator(value={self.original_input!r}, is_valid={self.is_valid}, error={self.error})"

    def __bool__(self) -> bool:
        return self.is_valid
