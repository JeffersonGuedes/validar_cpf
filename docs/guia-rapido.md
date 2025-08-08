# Guia rápido

## Instalação (local)
Este projeto usa layout `src/`. Para a documentação e exemplos funcionarem sem empacotar:
- Opção A (recomendado para docs): `mkdocs.yml` já adiciona `src/` via mkdocstrings.
- Opção B (execução local): defina `PYTHONPATH` ou instale como pacote.

PowerShell:
```powershell
$env:PYTHONPATH = "$PWD\src"
python
```

## Uso básico
```python
from cpf import CPFValidator, clean_cpf, format_cpf, CPFError

v = CPFValidator("529.982.247-25")
print(v.is_valid)       # True
print(str(v))           # 529.982.247-25

v2 = CPFValidator("111.111.111-11")
print(v2.is_valid)      # False
print(v2.error)         # CPFError.repeat_digits
print(str(v2))          # CPF inválido (REPEATED_DIGITS): 111.111.111-11
```

## Helpers
```python
from cpf import clean_cpf, format_cpf

cleaned = clean_cpf("529.982.247-25")  # "52998224725"
formatted = format_cpf(cleaned)        # "529.982.247-25"
```

## Erros tipados
```python
from cpf import CPFError
# Possíveis: empty, non_digits_chars, invalid_length, repeat_digits, invalid_check_digits
```