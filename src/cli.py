from cpf import CPFValidator, format_cpf


def main():
    cpf = input("Digite o CPF (ou 'sair' para encerrar): ")
    validator = CPFValidator(cpf)
    print(f"CPF válido: {validator.is_valid}")
    print(validator)

    validator = format_cpf(validator.cpf)
    print(validator)
if __name__ == "__main__":
    main()
