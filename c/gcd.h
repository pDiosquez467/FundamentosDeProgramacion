#ifndef GCD_H
#define GCD_H

/**
 * @file gcd.h
 * @brief Proporciona la función para calcular el máximo común divisor (MCD) de dos números enteros.
 */

/**
 * @brief Calcula el máximo común divisor (MCD) de dos números enteros.
 *
 * Esta función utiliza el algoritmo de Euclides para calcular el MCD de dos números enteros no negativos.
 * Es una función recursiva que se basa en la propiedad de que el MCD de dos números `a` y `b` (donde `a >= b`)
 * es el mismo que el MCD de `b` y `a % b`.
 *
 * @param a El primer número entero. Debe ser mayor o igual a 0.
 * @param b El segundo número entero. Debe ser mayor o igual a 0.
 * @return El máximo común divisor de `a` y `b`. Si ambos números son 0, el comportamiento no está definido.
 *
 * @note Esta función no verifica si los números son negativos. Es responsabilidad del usuario garantizar
 *       que los argumentos sean no negativos.
 */
int _gcd(int a, int b);

#endif 