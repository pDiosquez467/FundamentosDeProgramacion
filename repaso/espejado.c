// Implementá una función recursiva que reciba un entero no negativo e imprima dicho número espejado.

#include <stdio.h>

/**
 * @brief Imprime un número entero no negativo en orden inverso (espejado).
 * 
 * Esta función recursiva imprime un número entero no negativo de manera que
 * los dígitos se muestran en orden inverso al original. Por ejemplo, si el 
 * número es `4312`, la salida será `2134`.
 * 
 * @param n El número entero no negativo que se desea imprimir en orden inverso.
 */
void imprimir_espejado(int n) {
    if (n == 0) {
        printf("\n");
        return;
    }

    printf("%d", n % 10);

    imprimir_espejado(n / 10);
}

int main(void) {
    imprimir_espejado(4312);
    return 0;
}