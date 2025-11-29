// Prototipos de funciones
int posicion_minimo_desde(const int *numeros, int len, int desde);
void swap(int *numeros, int s, int e);
void ordenar_seleccion(int *numeros, int len);

// Función que busca la posición del valor mínimo en el arreglo desde un índice dado
int posicion_minimo_desde(const int *numeros, int len, int desde) {
    if (desde >= len) {
        return -1; // Índice no válido
    }
    if (desde == len - 1) {
        return desde; // Caso base: el último elemento es el mínimo
    }

    // Llamada recursiva para encontrar la posición del mínimo en la parte restante
    int pos_min_actual = posicion_minimo_desde(numeros, len, desde + 1);
    
    // Comparar el elemento actual con el mínimo encontrado
    return (numeros[desde] < numeros[pos_min_actual]) ? desde : pos_min_actual;
}

// Función que intercambia dos elementos en un arreglo
void swap(int *arr, int s, int e) {
    int aux = arr[s];
    arr[s] = arr[e];
    arr[e] = aux;   
}

// Función que ordena un arreglo de enteros usando el algoritmo de selección
void ordenar_seleccion(int *numeros, int len) {
    for (int i = 0; i < len - 1; i++) { // Cambiado a len - 1 para evitar errores
        // Encontrar la posición del mínimo en la parte no ordenada
        int pos_min = posicion_minimo_desde(numeros, len, i);
        // Intercambiar el elemento actual con el mínimo encontrado
        swap(numeros, i, pos_min);
    }
}
