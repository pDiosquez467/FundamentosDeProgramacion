// Escribir una función que dados dos números x e y imprima:

//     x es mayor que y, si x es mayor que y,

//     x e y son iguales, si los números son iguales.

#include <stdio.h>

/**
 * @brief Compara dos números enteros e imprime el resultado.
 *
 * Esta función recibe dos números enteros, `x` e `y`, y determina 
 * si `x` es mayor, menor o igual a `y`. Imprime un mensaje en cada 
 * caso para indicar la relación entre los números.
 *
 * @param x El primer número entero.
 * @param y El segundo número entero.
 */
void comparar(int x, int y) {
    if (x == y) {
        printf("%d y %d son iguales\n", x, y);
    } else if (x > y) {
        printf("%d es mayor que %d\n", x, y);
    } else {
        printf("%d es menor que %d\n", x, y);
    }
}