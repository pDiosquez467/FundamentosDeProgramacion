// Escribir en C una función que pida al usuario que ingrese un número natural e imprima por pantalla los primeros n números primos.
// Se debe implementar una función auxiliar es_primo que recibe un número y devuelve true o false dependiendo si el 
// número es primo o no. Por ej, si el usuario ingresa 4, debe imprimir 2,3,5,7.

#include <stdbool.h>
#include <stdio.h>
#include <math.h>

/**
 * @brief Determina si un número es primo.
 *
 * La función verifica si un número entero positivo dado es primo, devolviendo `true` si lo es,
 * y `false` en caso contrario. Utiliza optimizaciones básicas que reducen las operaciones requeridas
 * para identificar factores.
 *
 * @param numero El número entero a verificar.
 * @return `true` si el número es primo, `false` en caso contrario.
 */
bool es_primo(int numero) {
    if (numero <= 1) {
        return false;  
    }
    if (numero == 2 || numero == 3) {
        return true;  
    }
    if (numero % 2 == 0 || numero % 3 == 0) {
        return false;  
    }

    for (int i = 5; i * i <= numero; i += 6) {
        if (numero % i == 0 || numero % (i + 2) == 0) {
            return false;  
        }
    }

    return true;
}

/**
 * @brief Imprime los primeros n números primos.
 *
 * La función solicita un número natural al usuario y, en caso de que sea válido,
 * imprime los primeros n números primos en orden ascendente.
 *
 * @param cantidad_primos La cantidad de números primos a imprimir.
 */
void imprimir_primeros_n_primos(int cantidad_primos) {
    int contador_primos = 0;
    int numero_actual = 2;

    while (contador_primos < cantidad_primos) {
        if (es_primo(numero_actual)) {
            printf("%d ", numero_actual);
            contador_primos++;
        }
        numero_actual++;
    }
    printf("FIN\n");
}

int main(void) {
    int n;
    printf("Ingrese la cantidad de números primos a mostrar: ");
    scanf("%d", &n);

    if (n > 0) {
        imprimir_primeros_n_primos(n);
    } else {
        printf("Por favor, ingrese un número natural positivo.\n");
    }

    return 0;
}