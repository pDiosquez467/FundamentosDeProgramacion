// Implementar las siguientes funciones, equivalentes al ejercicio 28 de la guía 1, retornando los resultados
// por la interfaz:

//     void suma(int a, int b, long int * suma),

//     void resta(int a, int b, long int * resta),

//     void producto(int multiplicando, int multiplicador, float * producto),

//     void division(int dividendo, int divisor, double *), y

//     mod(): retorna el resto de una división.


#include <stdio.h>

/**
 * @brief Calcula la suma de dos enteros y almacena el resultado en una variable de tipo long int.
 *
 * La función toma dos números enteros como entrada y calcula su suma, almacenando
 * el resultado en la dirección de memoria proporcionada por el puntero `suma`.
 *
 * @param a Primer número entero a sumar.
 * @param b Segundo número entero a sumar.
 * @param suma Puntero a una variable de tipo long int donde se almacenará el resultado de la suma.
 *
 * @note La función no devuelve ningún valor directamente, pero modifica el valor
 * apuntado por el puntero `suma`.
 */
void suma(int a, int b, long int *suma) {
    *suma = (long int)(a + b);
}

/**
 * @brief Calcula la resta de dos enteros y almacena el resultado en una variable de tipo long int.
 *
 * La función toma dos números enteros como entrada y calcula su diferencia, almacenando
 * el resultado en la dirección de memoria proporcionada por el puntero `resta`.
 *
 * @param a Minuendo.
 * @param b Sustraendo.
 * @param resta Puntero a una variable de tipo long int donde se almacenará el resultado de la resta.
 */
void resta(int a, int b, long int *resta) {
    *resta = (long int)(a - b);
}

/**
 * @brief Calcula el producto de dos enteros y almacena el resultado en una variable de tipo float.
 *
 * La función toma dos números enteros y calcula su producto, almacenando
 * el resultado en la dirección de memoria proporcionada por el puntero `producto`.
 *
 * @param multiplicando Primer factor de la multiplicación.
 * @param multiplicador Segundo factor de la multiplicación.
 * @param producto Puntero a una variable de tipo float donde se almacenará el resultado del producto.
 */
void producto(int multiplicando, int multiplicador, float *producto) {
    *producto = (float)(multiplicando * multiplicador);
}

/**
 * @brief Calcula la división de dos enteros y almacena el resultado en una variable de tipo double.
 *
 * La función toma dos números enteros y calcula su cociente, almacenando
 * el resultado en la dirección de memoria proporcionada por el puntero `cociente`.
 * Si el divisor es 0, la función no realiza ninguna operación.
 *
 * @param dividendo El número a dividir.
 * @param divisor El número por el cual se divide.
 * @param cociente Puntero a una variable de tipo double donde se almacenará el resultado de la división.
 *
 * @note Si el divisor es 0, la función no realiza la operación para evitar la división por cero.
 */
void division(int dividendo, int divisor, double *cociente) {
    if (divisor == 0) {
        return; // No se puede dividir por cero
    }
    *cociente = (double)dividendo / divisor;
}

/**
 * @brief Calcula el resto de la división de dos enteros y almacena el resultado en una variable de tipo int.
 *
 * La función toma dos números enteros y calcula el residuo de la división, almacenando
 * el resultado en la dirección de memoria proporcionada por el puntero `resto`.
 * Si el divisor es 0, la función no realiza ninguna operación.
 *
 * @param dividendo El número del cual se obtiene el resto.
 * @param divisor El número por el cual se divide.
 * @param resto Puntero a una variable de tipo int donde se almacenará el resto de la división.
 *
 * @note Si el divisor es 0, la función no realiza la operación para evitar la división por cero.
 */
void resto(int dividendo, int divisor, int *resto) {
    if (divisor == 0) {
        return; // No se puede calcular el resto con divisor cero
    }
    *resto = dividendo % divisor;
}