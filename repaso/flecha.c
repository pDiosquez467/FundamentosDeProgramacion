#include <stddef.h>
#include <stdio.h>

/**
 * @brief Imprime una flecha hacia la derecha de longitud `n` con un carácter específico.
 * 
 * La función `imprimir_flecha` toma un número entero positivo `n` y un carácter `c` para imprimir
 * una flecha hacia la derecha con `n` líneas. La flecha tiene una parte superior formada por `n-1` líneas,
 * una línea central de longitud `n` y una parte inferior que simula la cola de la flecha con `n-1` líneas.
 * 
 * Ejemplo de ejecución para `n = 4`:
 * ```
 * *
 *  *
 *   *
 * ****
 *   *
 *  *
 * *
 * ```
 * 
 * @param n Longitud de la flecha. Debe ser un número entero positivo.
 * @param c Carácter utilizado para dibujar la flecha.
 */
void imprimir_flecha(size_t n, char c) {
    for (size_t i = 0; i < n - 1; i++) {
        for (size_t j = 0; j < i; j++) {
            printf(" ");
        }
        printf("%c\n", c);
    }

    for (size_t i = 0; i < n; i++) {
        printf("%c", c);
    }
    printf("\n");

    for (size_t i = 0; i < n - 1; i++) {
        // Imprime los espacios para desplazarse hacia la izquierda a medida que la colita de la flecha se cierra.
        for (size_t j = 0; j < n - i - 2; j++) {
            printf(" ");
        }
        printf("%c\n", c);
    }
}

int main(void) {
    imprimir_flecha(4, '*');
    return 0;
}