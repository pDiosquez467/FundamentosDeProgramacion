// Escribir un programa en C que pida un número al usuario, imprima un mensaje indicando si es primo o no, y
// repita lo mismo hasta que el usuario ingrese -1.

#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

/// @brief Verifica si un número entero es primo.
/// @param n El número a verificar.
/// @return true si n es primo, false en caso contrario.
bool es_primo(int n);

/// @brief Verifica si un número tiene divisores propios.
/// @param n El número a verificar.
/// @return true si n tiene divisores propios, false en caso contrario.
bool tiene_divisores_propios(int n);

/// @brief Verifica si un número tiene divisores propios desde un divisor dado.
/// @param n El número a verificar.
/// @param d El divisor desde el cual comenzar la verificación.
/// @return true si n tiene divisores propios a partir de d, false en caso contrario.
bool tiene_divisores_propios_desde(int n, int d);

int main(void) {
    char buf[10];

    while (true) {
        printf("Ingrese un número. Corta con -1: ");

        if (fgets(buf, sizeof(buf), stdin) == NULL) continue;

        int numero = atoi(buf);

        if (numero == -1) break;

        if (es_primo(numero)) {
            printf("%d >>> primo\n", numero);
        } else {
            printf("%d >>> NO primo\n", numero);
        }
    }

    return 0;
}

bool es_primo(int n) {
    return (n > 1) && !tiene_divisores_propios(n);
}

bool tiene_divisores_propios(int n) {
    return tiene_divisores_propios_desde(n, 2);
}

bool tiene_divisores_propios_desde(int n, int d) {
    if (d == n) {
        return false;  // No hay divisores propios
    }
    return n % d == 0 || tiene_divisores_propios_desde(n, d + 1);
}