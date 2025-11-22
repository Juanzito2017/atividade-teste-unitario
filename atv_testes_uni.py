def conversorTemperatura(opcao1: str, graus: float) -> float:
    """
    >>> conversorTemperatura("1", 0)
    32.0
    >>> conversorTemperatura("1", 100)
    212.0
    >>> conversorTemperatura("2", 32)
    0.0
    >>> conversorTemperatura("2", 212)
    100.0
    
    # Teste de exceção para opção inválida
    >>> conversorTemperatura("3", 25)
    Traceback (most recent call last):
        ...
    ValueError: Opção inválida. Use '1' (C -> F) ou '2' (F -> C).
    
    # Teste de exceção para entrada não numérica
    >>> conversorTemperatura("1", "abc")
    Traceback (most recent call last):
        ...
    ValueError: O valor de graus deve ser um número válido.
    """
    try:
        graus = float(graus)
    except ValueError:
        raise ValueError("O valor de graus deve ser um número válido.")

    if opcao1 == "1":
        return (graus * 9 / 5) + 32
    elif opcao1 == "2":
        return (graus - 32) * 5 / 9
    else:
        raise ValueError("Opção inválida. Use '1' (C -> F) ou '2' (F -> C).")


def calcular_multa(velocidade: str) -> float:
    """
    >>> calcular_multa("50")
    0.0
    >>> calcular_multa("60")
    0.0
    >>> calcular_multa("61")
    203.0
    >>> calcular_multa("80")
    260.0
    >>> calcular_multa("60.5")
    201.5
    
    # Teste de exceção para velocidade negativa (v < 0)
    >>> calcular_multa("-10")
    Traceback (most recent call last):
        ...
    ValueError: Entrada inválida. A velocidade não pode ser negativa.
    
    # Teste de exceção para entrada não numérica (v != num)
    >>> calcular_multa("abc")
    Traceback (most recent call last):
        ...
    ValueError: Entrada inválida. A velocidade deve ser um número.
    """
    LIMITE_VELOCIDADE = 60.0
    VALOR_BASE = 200.00
    VALOR_KM_EXTRA = 3.00

    try:
        v = float(velocidade)
    except ValueError:
        raise ValueError("Entrada inválida. A velocidade deve ser um número.")

    if v < 0:
        raise ValueError("Entrada inválida. A velocidade não pode ser negativa.")

    if v > LIMITE_VELOCIDADE:
        excesso = v - LIMITE_VELOCIDADE
        multa = VALOR_BASE + (excesso * VALOR_KM_EXTRA)
        return round(multa, 2)
    else:
        return 0.0


if __name__ == "__main__":
    import doctest
    print("Executando doctests...")
    doctest.testmod(verbose=True)
