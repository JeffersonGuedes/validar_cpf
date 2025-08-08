# Validador de CPF

Biblioteca simples e sem dependências de runtime para limpar, formatar e validar CPFs, com classificação de erros tipados.

- Módulo principal: `cpf.validator`
- Erros tipados: `cpf.cpf_error.CPFError`
- Helpers: `clean_cpf`, `format_cpf`
- Classe: `CPFValidator`

## Recursos
- Aceita CPF com/sem pontuação (., - e espaços).
- Rejeita dígitos repetidos (ex.: 111.111.111-11).
- Valida dígitos verificadores.
- Expõe erro tipado (`CPFError`) quando inválido.

## Estrutura do projeto
```
validar-cpf/
  src/
    cpf/
      __init__.py
      validator.py
      cpf_error.py
  tests/
    conftest.py
    test_validator.py
  docs/
    index.md
    guia-rapido.md
    contribuindo.md
  mkdocs.yml
  README.md
```

Layout: `src/` (imports no código e testes via `from cpf import ...`).

## Requisitos
- Python 3.10+ (recomendado)
- Sem dependências em produção
- Para testes: `pytest`

## Instalação/ambiente (Windows/PowerShell)
Crie um ambiente virtual:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Como o projeto usa layout `src/`, para importar o pacote localmente você pode:
- Opção A (rápida em sessão atual): definir PYTHONPATH
```powershell
$env:PYTHONPATH = "$PWD\src"
```
- Opção B (somente para testes): instalar as deps de dev
```powershell
pip install -r requirements.txt
```

## Uso básico
```python
from cpf import CPFValidator, clean_cpf, format_cpf, CPFError

v = CPFValidator("529.982.247-25")
print(v.is_valid)  # True
print(str(v))      # 529.982.247-25

v2 = CPFValidator("111.111.111-11")
print(v2.is_valid)     # False
print(v2.error)        # CPFError.repeat_digits
print(v2.error.value)  # "REPEATED_DIGITS"
# Se definiu .message em CPFError:
# print(v2.error.message)  # "CPF com todos os dígitos iguais é inválido."
```

Helpers:
```python
from cpf import clean_cpf, format_cpf

cleaned = clean_cpf("529.982.247-25")  # "52998224725"
formatted = format_cpf(cleaned)        # "529.982.247-25"
```

## API rápida
- `clean_cpf(value: str|int|None) -> str`: remove tudo que não é dígito.
- `format_cpf(cleaned: str) -> str`: formata `XXXXXXXXXXX` em `XXX.XXX.XXX-XX`.
- `CPFValidator(value)`: valida na construção
  - `.is_valid: bool`
  - `.cpf: str` (somente dígitos)
  - `.original_input: str`
  - `.error: Optional[CPFError]`
  - `str(obj)`: CPF formatado se válido; mensagem “CPF inválido (...): <entrada>” se inválido.
- `CPFError`: enum de erros (ex.: `empty`, `non_digits_chars`, `invalid_length`, `repeat_digits`, `invalid_check_digits`).

## Testes
Executar testes:
```powershell
pytest -q
```
Os testes usam `tests/conftest.py` para adicionar `src/` ao `sys.path`. Se rodar fora do pytest, defina:
```powershell
$env:PYTHONPATH = "$PWD\src"
```

## Documentação (MkDocs)
Servidor local:
```powershell
pip install mkdocs
mkdocs serve
```
Arquivos em `docs/` e configuração em `mkdocs.yml`.

## Solução de problemas
- ImportError: attempted relative import with no known parent package  
  Use imports absolutos (`from cpf import ...`) e garanta `src/` no `PYTHONPATH` (ou rode via pytest com `tests/conftest.py`).
- NameError: name 're' is not defined  
  Certifique-se de que
