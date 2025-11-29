// Escribir una función que dadas las coordenadas de un vector en R3, devuelva la norma del mismo.

#include <math.h> 

/**
 * @brief Calcula el cuadrado de un número.
 * 
 * Esta función toma un número real y devuelve su cuadrado.
 *
 * @param x Número cuyo cuadrado se desea calcular.
 * @return El cuadrado del número dado.
 */
float cuad(float x) {
    return x * x;
}

/**
 * @brief Calcula la norma de un vector en R3.
 * 
 * Esta función recibe las coordenadas de un vector en el espacio tridimensional
 * (R3) y devuelve la norma del mismo, que se calcula como la raíz cuadrada de
 * la suma de los cuadrados de sus componentes.
 *
 * @param x Componente en el eje x del vector.
 * @param y Componente en el eje y del vector.
 * @param z Componente en el eje z del vector.
 * @return La norma del vector.
 */
float norma(float x, float y, float z) {
    return sqrt(cuad(x) + cuad(y) + cuad(z));
}