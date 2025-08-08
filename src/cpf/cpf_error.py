from enum import Enum


class CPFError(Enum):
    empty = "EMPTY"
    non_digits_chars = "NON_DIGIT_CHARS"
    invalid_length = "INVALID_LENGTH"
    repeat_digits = "REPEATED_DIGITS"
    invalid_check_digits = "CHECK_DIGIT_MISMATCH"

    @property
    def message(self) -> str:
        return {
            CPFError.empty: "Entrada vazia.",
            CPFError.non_digits_chars: "Contém caracteres não numéricos.",
            CPFError.invalid_length: "CPF deve ter 11 dígitos.",
            CPFError.repeat_digits: "CPF com todos os dígitos iguais é inválido.",
            CPFError.invalid_check_digits: "Dígitos verificadores inválidos.",
        }[self]
