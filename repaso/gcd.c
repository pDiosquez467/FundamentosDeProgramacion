// Implementá una función recursiva que calcule el máximo común divisor (gcd) de 2 enteros e . El gcd de los enteros e

// es el mayor entero que divide a ambos números con resto cero.


#include <stdio.h>
#include <stdlib.h>

/**
 * @brief Calcula el máximo común divisor (MCD) de dos números enteros usando un método recursivo basado en la resta.
 * 
 * La función `gcd` (greatest common divisor) encuentra el MCD de los enteros `n` y `m` utilizando un enfoque recursivo que aplica
 * el algoritmo de Euclides basado en la resta. Este algoritmo es una variante del método más común que usa divisiones, 
 * y se basa en la propiedad de que `gcd(a, b) = gcd(a - b, b)` si `a > b`.
 * 
 * @param n El primer número entero positivo.
 * @param m El segundo número entero positivo.
 * @return El MCD de `n` y `m`.
 */
int gcd(int m, int n) {
    if (n == m) {
        return m;
    }

    if (m > n) {
        return gcd(m - n, n);
    }

    return gcd(m, n - m);
}

/**
 * @brief Calcula el máximo común divisor (MCD) de dos números enteros usando el algoritmo de Euclides.
 * 
 * La función `gcd` (greatest common divisor) encuentra el MCD de los enteros `x` e `y` de forma recursiva. 
 * Este método se basa en la propiedad de que `gcd(a, b) = gcd(b, a % b)`, y es una de las formas más eficientes 
 * de calcular el MCD.
 * 
 * @param x El primer número entero positivo.
 * @param y El segundo número entero positivo.
 * @return El MCD de `x` e `y`.
 */
int gcd(int x, int y) {
    if (y == 0) {
        return x;
    }
    
    return gcd(y, x % y);
}

/**
 * @brief Encuentra el primer divisor común de dos números enteros de manera iterativa.
 * 
 * La función `gcd` busca el máximo común divisor (MCD) de los enteros `n` y `m` iterando desde `2` en adelante 
 * hasta encontrar el primer divisor común. Este enfoque es una variante simple de la búsqueda de divisores 
 * comunes, pero no garantiza encontrar el mayor divisor.
 * 
 * @param n El primer número entero positivo.
 * @param m El segundo número entero positivo.
 * @return El primer divisor común de `n` y `m` encontrado, o `cd` si es el mismo para ambos.
 */
int gcd(int n, int m) {
    int cd = 2; 
    while (1) {
        if (n % cd == 0 && m % cd == 0) {
            return cd; 
        }

        cd++; 
    }
}


int main(void){
    int num1 = 124, num2 = 64;
    printf("gcd(%d, %d) = %d\n", num1, num2, gcd(num1, num2));

    return EXIT_SUCCESS;
}