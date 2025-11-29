// Escribir una función en C que reciba un arreglo de enteros, su largo, y un número y devuelva la cantidad de veces 
// que aparece ese número en el arreglo. Mostrar su correcto funcionamiento escribiendo un programa (un main) que
// permita probarla pidiéndole un entero al usuario para buscar en un arreglo predefinido.

#include <stdio.h>
#include <stdlib.h>

/**
 * Cuenta la cantidad de apariciones de un valor en un arreglo de enteros,
 * comenzando desde un índice específico de manera recursiva.
 *
 * @param arr Arreglo de enteros.
 * @param len Longitud del arreglo.
 * @param valor Valor a buscar en el arreglo.
 * @param d Índice de inicio para la búsqueda.
 * @return La cantidad de veces que el valor aparece en el arreglo desde el índice d.
 */
int cant_apariciones_desde(int* arr, int len, int valor, int d) {
    if (d == len) {
        return 0;
    }

    int cant_apariciones_al_momento = cant_apariciones_desde(arr, len, valor, d + 1);
    return (arr[d] == valor ? 1 : 0) + cant_apariciones_al_momento;
}

/**
 * Cuenta la cantidad de apariciones de un valor en un arreglo de enteros.
 *
 * @param arr Arreglo de enteros.
 * @param len Longitud del arreglo.
 * @param valor Valor a buscar en el arreglo.
 * @return La cantidad de veces que el valor aparece en el arreglo.
 */
int cant_apariciones(int* arr, int len, int valor) {
    return cant_apariciones_desde(arr, len, valor, 0);
}

/**
 * Función principal que solicita un valor al usuario, busca dicho valor
 * en un arreglo predefinido y muestra la cantidad de apariciones.
 *
 * @return 0 si la ejecución es exitosa, 1 si ocurre un error de entrada.
 */
int main(void) {
    char buf[20];

    int arr[] = {12, 4, 54, 4, 5, 4, 4, 4, 0};
    printf("Ingrese un valor: ");

    if (fgets(buf, sizeof(buf), stdin) == NULL) {
        return 1;  // Error de entrada
    }

    int valor = atoi(buf);
    printf("Cantidad de apariciones de %d: %d\n", valor, cant_apariciones(arr, 9, valor));

    return 0;
}