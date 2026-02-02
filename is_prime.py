def is_prime(n):
    """Determina si un número es primo.

    Args:
        n: Número entero a evaluar.

    Returns:
        True si el número es primo, False en caso contrario.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    numero = int(input("Ingresa un número: "))
    if is_prime(numero):
        print(f"{numero} es primo")
    else:
        print(f"{numero} no es primo")
