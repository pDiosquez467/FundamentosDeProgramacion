// Escribir en C un programa que pide al usuario un número n >= 1 (repitiendo hasta que el número ingresado sea válido),
// y luego imprime un triángulo de altura n. Ejemplo:

// Ingrese la altura del triangulo: 3
// *
// **
// ***

#include <stdio.h>
#include <stdlib.h>

/**
 * @brief Imprime un triángulo de altura dada usando un carácter específico.
 *
 * @param altura La altura del triángulo.
 * @param caracter El carácter utilizado para formar el triángulo.
 */
void imprimir_triangulo(int altura, char caracter) {
    for (size_t i = 0; i < altura; i++) {
        for (size_t j = 0; j <= i; j++) {
            printf("%c", caracter);
        }
        printf("\n");
    }
}

/**
 * @brief Solicita al usuario que ingrese un número entero positivo.
 *
 * @param mensaje Mensaje que se muestra al usuario para solicitar el número.
 * @return El número entero positivo ingresado por el usuario.
 */
int solicitar_numero(const char* mensaje) {
    char buf[20];
    while (1) {
        printf("%s", mensaje);
        if (fgets(buf, sizeof(buf), stdin) == NULL) {
            continue;
        }    
        int numero = atoi(buf);
        if (numero > 0) {
            return numero;
        }
        printf("Asegúrese de ingresar un número entero positivo.\n");
    }
}

/**
 * @brief Función principal que solicita al usuario la altura de un triángulo
 *        y lo imprime usando el carácter '*'.
 *
 * @return 0 si el programa se ejecuta correctamente.
 */
int main(void) {
    int altura = solicitar_numero("Ingrese la altura del triángulo: ");
    imprimir_triangulo(altura, '*');
    return 0;
}