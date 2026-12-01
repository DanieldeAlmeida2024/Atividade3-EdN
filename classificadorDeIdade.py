def classificar_idade(idade: int) -> str:
    if type(idade) is not int or idade < 0:
        raise ValueError("Informe uma idade inteira não negativa.")
    if idade <= 12:
        return "Criança"
    if idade <= 17:
        return "Adolescente"
    if idade <= 59:
        return "Adulto"
    return "Idoso"


def main() -> None:
    try:
        idade = int(input("Digite sua idade: "))
        faixa = classificar_idade(idade)
    except (ValueError, EOFError):
        raise SystemExit("Erro: informe uma idade inteira não negativa.") from None
    print(faixa)


if __name__ == "__main__":
    main()
