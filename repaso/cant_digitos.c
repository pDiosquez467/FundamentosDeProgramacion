// Implementá una función recursiva que retorne la cantidad de dígitos de un número entero.

#include <stdio.h>

/**
 * @brief Calcula la cantidad de dígitos de un número entero.
 * 
 * Esta función recursiva cuenta cuántos dígitos tiene un número entero,
 * considerando tanto números positivos como negativos. Si el número es negativo,
 * se convierte a su valor absoluto antes de contar los dígitos.
 * 
 * @param n El número entero del que se quiere contar la cantidad de dígitos.
 * @return La cantidad de dígitos del número.
 */
int cantidad_digitos(int n) {
    if (n < 0) {
        n = -n;
    }
    
    if (n <= 9) {
        return 1;
    }

    return 1 + cantidad_digitos(n / 10);
}

int main() {
    int num = -12345;
    printf("La cantidad de dígitos de %d es: %d\n", num, cantidad_digitos(num));
    return 0;
}
