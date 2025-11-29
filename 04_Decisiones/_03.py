def imprimir_matriz_identidad(dim: int) -> None:
    "Imprime la matriz identidad correspondiente a la dimensión dada por parámetro."
    for i in range(dim):
        for j in range(dim):
            if i == j:
                print(1, end=' ')
                continue
            print(0, end=' ')
        print()
