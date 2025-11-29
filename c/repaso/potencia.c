// Implementar en C la función potencia(), que recibe la base (número entero) y el exponente (número entero no negativo)
// y devuelva el resultado de elevar la base al exponente.
// Nota: no pueden incluir bibliotecas para resolver la potencia, por lo que la funcion math.pow no está disponible para usar.

#include <stdio.h>

/**
 * @brief Calcula la potencia de una base elevada a un exponente de forma iterativa.
 * 
 * @param base La base de la potencia (número entero).
 * @param exponente El exponente al que se eleva la base (número entero no negativo).
 * @return El resultado de elevar la base al exponente.
 */
int potencia(int base, unsigned int exponente) {
    int resultado = 1;
    for (unsigned int i = 0; i < exponente; i++) {
        resultado *= base;
    }
    return resultado;
}

/**
 * @brief Calcula la potencia de una base elevada a un exponente de forma recursiva.
 * 
 * @param base La base de la potencia (número entero).
 * @param exp El exponente al que se eleva la base (número entero no negativo).
 * @return El resultado de elevar la base al exponente.
 * 
 * @note Usa el método de exponenciación rápida para reducir el número de multiplicaciones
 *       en el caso de exponentes grandes.
 */
int potencia_rec(int base, unsigned int exp) {
    if (exp == 0) {
        return 1;
    }

    int mitad_pot = potencia_rec(base, exp / 2);
    
    if (exp % 2 == 0) {
        return mitad_pot * mitad_pot;
    } else {
        return mitad_pot * mitad_pot * base;
    }
}

int main() {
    int base = 2;
    unsigned int exponente = 10;

    printf("Potencia iterativa: %d^%u = %d\n", base, exponente, potencia(base, exponente));
    printf("Potencia recursiva: %d^%u = %d\n", base, exponente, potencia_rec(base, exponente));

    return 0;
}


int main(void){
    printf("%d^%d = %d\n", 3, 20, potencia_rec(3, 20));
    printf("%d^%d = %d\n", 3, 20, potencia(3, 20));
    return 0;
}