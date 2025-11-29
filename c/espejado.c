// Escribir una función que dado un número entero lo imprima espejado. Por ejemplo: 9511 se 
// imprime como 1159. Sugerencia: utilice los operadores módulo % y división /.

#include <stdio.h>

/**
 * Imprime el número entero n de forma invertida.
 * 
 * La función toma un número entero y lo imprime dígito por dígito en orden inverso
 * utilizando recursión. Por ejemplo, si n = 1234, el resultado será "4321".
 * 
 * @param n El número entero a invertir e imprimir.
 */
void espejado(int n) {
    if (n < 0) {
        printf("-"); 
        n = -n;      
    }
    
    if (n < 10) {
        printf("%d", n);
        return;
    }
    
    int resto = n % 10;
    printf("%d", resto);
    espejado(n / 10);
}

int main() {
    int numero;
    printf("Introduce un número entero: ");
    scanf("%d", &numero);
    printf("Número invertido: ");
    espejado(numero);
    printf("\n");
    return 0;
}