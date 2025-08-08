# Contribuindo

## Ambiente (Windows/PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Testes
```powershell
pytest -q
```

## Documentação
```powershell
pip install -r requirements-docs.txt
mkdocs serve
```

## Estrutura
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
```