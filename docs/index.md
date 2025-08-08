# Validador de CPF

Biblioteca simples para limpar, formatar e validar CPFs.

- Módulo principal: `cpf.validator`
- Erros tipados: `cpf.cpf_error.CPFError`
- Helpers: `clean_cpf`, `format_cpf`
- Classe: `CPFValidator`

Recursos:
- Aceita CPF com/sem pontuação
- Rejeita dígitos repetidos
- Valida dígitos verificadores
- Expõe erro tipado (`CPFError`) quando inválido

Requisitos:
- Python 3.10+
- Testes com `pytest`

Execute a documentação localmente:
```powershell
pip install mkdocs "mkdocstrings[python]"
mkdocs serve
```