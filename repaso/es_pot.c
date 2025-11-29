// Implementá una función recursiva que dados dos números n y b y retorne si es n potencia de b.

#include <stdbool.h>

/**
 * @brief Verifica recursivamente si un número n es una potencia de otro número b.
 * 
 * @param n El número a verificar.
 * @param b La base a comprobar.
 * @return true si n es una potencia de b, false en caso contrario.
 * 
 * La función utiliza la recursividad para dividir n por b en cada llamada.
 * Si n es divisible por b y al final se reduce a 1, entonces n es una potencia de b.
 * Si n no es divisible por b en algún punto, devuelve false.
 */
bool es_potencia(int n, int b) {
    if (n == 0) {
        return false;
    }

    if (n == 1) {
        return true;
    }

    return (n % b == 0) && es_potencia(n / b, b);
}