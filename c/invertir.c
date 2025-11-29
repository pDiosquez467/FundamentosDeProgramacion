#include <stdio.h>

// Función para calcular la longitud de una cadena
int strlen(const char *s) {
    int len = 0; // Inicializa el contador de longitud
    while (s[len] != '\0') { // Recorre la cadena hasta encontrar el carácter nulo
        len++; // Incrementa el contador por cada carácter
    }
    return len; // Devuelve la longitud de la cadena
}

// Función para invertir una cadena
void invertir(char *s, int tam) {
    int i = 0; // Inicializa el índice del inicio
    int j = tam - 1; // Inicializa el índice del final (último carácter válido)

    // Intercambia los caracteres desde el inicio y el final
    while (i < j) {
        // Intercambia los caracteres en las posiciones i y j
        char aux = s[i]; // Almacena el carácter en la posición i
        s[i] = s[j]; // Asigna el carácter en la posición j a la posición i
        s[j] = aux; // Asigna el carácter almacenado a la posición j
        
        // Avanza los índices hacia el centro
        i++; // Incrementa el índice del inicio
        j--; // Decrementa el índice del final
    }
}

// Función que sirve como envoltura para invertir una cadena
void invertir_cadena(char *s) {
    // Llama a la función invertir, pasando la cadena y su longitud
    invertir(s, strlen(s));
}

int main() {
    char str[] = "Hola, mundo!"; // Inicializa una cadena
    printf("Cadena original: %s\n", str); // Imprime la cadena original
    
    invertir_cadena(str); // Llama a la función para invertir la cadena
    
    printf("Cadena invertida: %s\n", str); // Imprime la cadena invertida
    return 0; // Termina el programa
}
