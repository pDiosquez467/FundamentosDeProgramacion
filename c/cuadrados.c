#include <stdio.h>
#include <stdlib.h>

#define CAPACIDAD_ENTRADA 20 // Capacidad máxima para la entrada del usuario

/**
 * @brief Calcula el cuadrado de un número entero.
 *
 * Esta función toma un número entero como entrada y devuelve su cuadrado.
 *
 * @param n El número entero a cuadrar.
 * @return El cuadrado de n.
 */
int cuad(int n);

int main(void) {
    char entrada[CAPACIDAD_ENTRADA]; 
    int min, n, max; 

    printf("Ingrese el valor mínimo: \n");
    fgets(entrada, sizeof(entrada), stdin); 
    min = atoi(entrada); 

    // Solicitar el salto al usuario
    printf("Ingrese el salto: \n");
    fgets(entrada, sizeof(entrada), stdin);
    n = atoi(entrada); 

    // Verificar que el salto no sea cero
    if (n == 0) {
        printf("El salto no puede ser cero.\n");
        return 1; // Salir del programa con un código de error
    }

    printf("Ingrese el valor máximo: \n");
    fgets(entrada, sizeof(entrada), stdin); 
    max = atoi(entrada); 

    for (int i = min; i <= max; i += n) {
        printf("%d %d\n", i, cuad(i)); 
    }
    printf("\n");

    return 0; 
}

/**
 * @brief Calcula el cuadrado de un número entero.
 *
 * Esta función toma un número entero como entrada y devuelve su cuadrado.
 *
 * @param n El número entero a cuadrar.
 * @return El cuadrado de n.
 */
int cuad(int n) {
    return n * n; 
}