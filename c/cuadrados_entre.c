// Escribir un programa que pida al usuario un valor mínimo, un valor máximo y un número n, e imprima
// una tabla con los cuadrados de los números entre el mínimo y el máximo inclusive, cada n números. Por ejemplo, min = 0, 
// max = 18, n = 5:
//     0 0 
//     5 25
//     10 100
//     15 225

#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

/**
 * @brief Calcula el cuadrado de un número.
 * 
 * @param n Número cuyo cuadrado se desea calcular.
 * @return El cuadrado de `n`.
 */
int cuad(int n) {
    return n * n;
}

/**
 * @brief Imprime los números entre `min` y `max` (inclusive) y sus cuadrados, con un intervalo `n`.
 * 
 * @param min Valor mínimo del rango.
 * @param max Valor máximo del rango.
 * @param n Intervalo entre números.
 * 
 * @note La función asume que `n` es positivo y `min <= max`.
 */
void imprimir_cuads_entre(int min, int max, int n) {
    if (n <= 0) {
        fprintf(stderr, "El intervalo (n) debe ser mayor que cero.\n");
        return;
    }

    for (int i = min; i <= max; i += n) {
        printf("%d %d\n", i, cuad(i));
    }
}

/**
 * @brief Solicita un número entero al usuario con un mensaje personalizado.
 * 
 * @param mensaje Mensaje a mostrar al usuario.
 * @return El número ingresado por el usuario, o `INT_MIN` en caso de error.
 */
int pedir_entero(const char *mensaje) {
    char buffer[32];
    printf("%s", mensaje);

    if (fgets(buffer, sizeof(buffer), stdin) == NULL) {
        fprintf(stderr, "Error al leer la entrada.\n");
        return INT_MIN;
    }

    char *endptr;
    long valor = strtol(buffer, &endptr, 10);

    if (*endptr != '\n' && *endptr != '\0') {
        fprintf(stderr, "Entrada inválida. Por favor, ingrese un número entero.\n");
        return INT_MIN;
    }
    if (valor < INT_MIN || valor > INT_MAX) {
        fprintf(stderr, "Número fuera de rango. Intente nuevamente.\n");
        return INT_MIN;
    }

    return (int)valor;
}

/**
 * @brief Función principal que solicita valores al usuario e imprime la tabla de cuadrados.
 * 
 * @return EXIT_SUCCESS si la ejecución es exitosa, de lo contrario EXIT_FAILURE.
 */
int main(void) {
    int min = pedir_entero("Ingrese el valor mínimo: ");
    int max = pedir_entero("Ingrese el valor máximo: ");
    int step = pedir_entero("Ingrese el step (n): ");

    if (min == INT_MIN || max == INT_MIN || step == INT_MIN) {
        fprintf(stderr, "Ocurrió un error al leer los valores. Intente nuevamente.\n");
        return EXIT_FAILURE;
    }

    if (min > max) {
        fprintf(stderr, "El valor mínimo no puede ser mayor que el máximo.\n");
        return EXIT_FAILURE;
    }

    if (step <= 0) {
        fprintf(stderr, "El step (n) debe ser un número mayor que cero.\n");
        return EXIT_FAILURE;
    }

    imprimir_cuads_entre(min, max, step);

    return EXIT_SUCCESS;
}
