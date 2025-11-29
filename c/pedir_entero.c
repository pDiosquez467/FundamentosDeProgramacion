// Implementar la función int pedir_entero(int min, int max, char mensaje[]), que debe imprimir el mensaje y luego
// esperar a que el usuario ingrese un valor. Si el valor ingresado no es un número entero, o no es un número entre
// min y max (inclusive), se le debe avisar al usuario y pedir el ingreso de otro valor. Una vez que el usuario ingresa
// un valor válido, la función lo debe devolver.

// Ejemplo con pedir_entero(-50, 50, "¿Cual es tu numero favorito?"):

// ¿Cual es tu numero favorito? [-50..50]:
// 100
// Por favor ingresa un numero entre -50 y 50.
// ¿Cual es tu numero favorito? [-50..50]:
// -60
// Por favor ingresa un numero entre -50 y 50.
// ¿Cual es tu numero favorito? [-50..50]:
// 51
// Por favor ingresa un numero entre -50 y 50.
// ¿Cual es tu numero favorito? [-50..50]:
// -16

// Nota: Se puede asumir que el valor ingresado siempre es un número.

#include <stdio.h>  // Para funciones de entrada y salida como printf y fgets.
#include <stdlib.h> // Para la conversión de cadenas a enteros con atoi.
#include <stdbool.h> // Para el uso del tipo bool y valores true/false.

/**
 * Función que pide al usuario un número entero dentro de un rango especificado.
 *
 * @param min El valor mínimo aceptable.
 * @param max El valor máximo aceptable.
 * @param mensaje El mensaje que se muestra al usuario solicitando el ingreso.
 * @return El número entero ingresado por el usuario dentro del rango especificado.
 */
int pedir_entero(int min, int max, char mensaje[]) {
    char entrada[10]; // Buffer para almacenar la entrada del usuario.
    while (true) {
        // Mostrar el mensaje solicitando un número en el rango especificado.
        printf("%s [%d..%d]:\n", mensaje, min, max);
        fgets(entrada, sizeof(entrada), stdin); // Leer la entrada del usuario.
        int numero = atoi(entrada); // Convertir la entrada a un entero.
        
        // Comprobar si el número está dentro del rango.
        if (numero >= min && numero <= max) {
            return numero; // Si es válido, devolver el número.
        }
        // Si no es válido, mostrar un mensaje de error.
        printf("Por favor ingresa un numero entre %d y %d.\n", min, max);
    }
}

int main(void) {
    // Llamar a la función pedir_entero con un rango de -50 a 50 y un mensaje personalizado.
    int numero = pedir_entero(-50, 50, "¿Cual es tu numero favorito?");
    // Mostrar el número ingresado por el usuario.
    printf("Número ingresado: %d\n", numero);
    return 0;
}