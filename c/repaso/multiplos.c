// Escribir un programa que pida dos números enteros al usuario (a y b) e imprima los primeros a múltiplos de b.
// El programa debe validar que cada número que ingrese el usuario sea un entero positivo y, en caso de que no lo sea,
// solicitarlo nuevamente (hasta que se ingrese algo correcto).

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

/**
 * @brief Imprime los primeros `a` múltiplos de `b`.
 * @param a Número de múltiplos a imprimir.
 * @param b Número base para calcular los múltiplos.
 * 
 * Imprime los múltiplos de `b` desde `0` hasta `(a-1)*b`.
 * Se utiliza el formato "múltiplo >> " seguido de "FIN" al final.
 */
void imprimir_multiplos(int a, int b) {
    for (int i = 0; i < a; i++) {
        printf("%d >> ", b * i);
    }
    printf("FIN\n");
}

/**
 * @brief Solicita al usuario un número entero positivo.
 * @param mensaje Mensaje a mostrar para solicitar el número.
 * @return El número entero positivo ingresado por el usuario.
 * 
 * La función imprime un mensaje hasta que el usuario ingrese un número entero positivo. 
 * Utiliza `fgets` para leer la entrada como cadena y luego convierte a entero con `atoi`. 
 * Si el número ingresado no es positivo, solicita nuevamente.
 */
int pedir_entero_positivo(const char *mensaje) {
    char buf[10];
    while (true) {
        printf("%s\n", mensaje);
        if (fgets(buf, sizeof(buf), stdin) == NULL) {
            continue;
        }
        int numero = atoi(buf);
        if (numero > 0) {
            return numero;
        }
        printf("Asegúrese de ingresar un número entero positivo\n");
    }
}

/**
 * @brief Programa principal. Pide dos números enteros positivos al usuario e imprime los primeros múltiplos.
 * 
 * La función principal ejecuta el flujo de control solicitando la cantidad de múltiplos y el número base.
 * Luego imprime los múltiplos solicitados utilizando la función `imprimir_multiplos`.
 * 
 * @return int 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    int a = pedir_entero_positivo("Cantidad de múltiplos:");
    int b = pedir_entero_positivo("Ingrese número:");
    printf("Primeros %d múltiplos de %d:\n", a, b);
    imprimir_multiplos(a, b);
    return 0;
}