// Implementar una función swap que reciba 2 datos a y b por puntero y los intercambie, de forma tal que b sea
// a y viceversa.

#include <stdio.h>
#include <string.h> // Para memcpy
#include <stdlib.h> // Para malloc y free

/**
 * @brief Intercambia los valores de dos variables de cualquier tipo de dato.
 *
 * Esta función genérica utiliza punteros de tipo `void` y `memcpy` para intercambiar
 * los valores de las variables apuntadas por `a` y `b`. La función es capaz de manejar
 * cualquier tipo de dato, siempre y cuando se le proporcione el tamaño correcto.
 *
 * @param a Puntero a la primera variable.
 * @param b Puntero a la segunda variable.
 * @param size Tamaño en bytes del tipo de dato de las variables (por ejemplo, `sizeof(int)`).
 *
 * @note La función realiza una asignación dinámica de memoria para la variable temporal.
 *       Se debe verificar que `malloc` no devuelva `NULL` para evitar errores de memoria.
 */
void swap(void *a, void *b, size_t size) {
    // Asigna memoria temporal para el intercambio
    void *temp = malloc(size);
    if (temp == NULL) {
        fprintf(stderr, "Error al asignar memoria\n");
        return; // Salida temprana en caso de error de asignación de memoria
    }

    // Copia el contenido de `a` en `temp`
    memcpy(temp, a, size);
    // Copia el contenido de `b` en `a`
    memcpy(a, b, size);
    // Copia el contenido de `temp` en `b`
    memcpy(b, temp, size);

    // Libera la memoria temporal
    free(temp);
}

int main() {
    // Ejemplo de uso con int
    int x = 5, y = 10;
    printf("Antes del swap: x = %d, y = %d\n", x, y);
    swap(&x, &y, sizeof(int));
    printf("Después del swap: x = %d, y = %d\n", x, y);

    // Ejemplo de uso con double
    double p = 1.5, q = 3.7;
    printf("Antes del swap: p = %.2f, q = %.2f\n", p, q);
    swap(&p, &q, sizeof(double));
    printf("Después del swap: p = %.2f, q = %.2f\n", p, q);

    return 0;
}