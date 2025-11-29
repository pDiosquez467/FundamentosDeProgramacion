/**
 * @brief Copia una cadena de caracteres desde una fuente a un destino.
 *
 * Esta función copia la cadena `origen` en el arreglo `destino`.
 * Se asume que `destino` apunta a un arreglo de caracteres con 
 * suficiente espacio (al menos strlen(origen) + 1) para almacenar 
 * la cadena copiada y el terminador nulo.
 *
 * @param origen Puntero a la cadena de caracteres que se desea copiar.
 * @param destino Puntero a la ubicación de memoria donde se copiará 
 *                la cadena.
 */
void strcpy(const char *origen, char *destino) {
    int s = 0; // Inicializamos el índice

    // Copiar cada carácter de origen a destino
    while (origen[s] != '\0') {
        destino[s] = origen[s]; // Copiamos el carácter actual
        s++; // Incrementamos el índice
    }
    
    destino[s] = '\0'; // Añadimos el terminador nulo al final
}