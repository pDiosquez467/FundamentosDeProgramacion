#include <stdbool.h>
#include <stdlib.h>

typedef struct vector {
    size_t tam;       
    int *valores;     
} vector_t;

// Crea un vector de tamaño `tam`.
// Si `tam == 0` o si alguna solicitud de memoria falla, devuelve `NULL`.
// POST: Devuelve un puntero a un `vector_t` de tamaño `tam`. Si alguna
//       solicitud de memoria falló o si `tam == 0`, devuelve `NULL` y libera
//       toda la memoria que sí se llegó a solicitar.
vector_t *vector_crear(size_t tam) {
    if (tam == 0) {
        return NULL;
    }

    vector_t *vector = malloc(sizeof(vector_t));
    if (vector == NULL) {  
        return NULL;
    }

    vector->valores = malloc(tam * sizeof(int));
    if (vector->valores == NULL) {  
        free(vector);
        return NULL; 
    }

    vector->tam = tam;
    return vector;  
}

// Destruye el vector y libera su memoria utilizada.
// PRE: el vector fue creado.
// POST: se eliminaron todos los elementos del vector.
void vector_destruir(vector_t *vector){
    if(vector != NULL){
        free(vector->valores);
        free(vector);
    }
}


// Almacena en `valor` el dato guardado en la posición `pos` del vector.
// PRE: El vector fue creado y `valor` no es NULL.
// POST: Se almacenó en el puntero `valor` el dato en la posición `pos`.
//       Devuelve `true` si la operación fue exitosa.
//       Devuelve `false` si la posición es inválida (fuera del rango del vector,
//       que va de 0 a `tamaño-1`).
bool vector_obtener(vector_t *vector, size_t pos, int *valor) {
    if (pos < vector->tam) {  
        *valor = vector->valores[pos];  
        return true;  
    }

    return false; 
}


// Almacena el valor en la posición `pos` del vector.
// PRE: El vector fue creado y `pos` es válida.
// POST: Se almacenó el valor en la posición `pos` si la posición es válida
//       (dentro del rango del vector, que va de 0 a `tamaño-1`).
//       Devuelve `true` si el valor fue guardado con éxito.
//       Devuelve `false` si la posición es inválida (fuera del rango).
bool vector_guardar(vector_t *vector, size_t pos, int valor) {
    if (pos < vector->tam) {  
        vector->valores[pos] = valor; 
        return true;  
    }

    return false;
}

// Devuelve el tamaño del vector.
// PRE: El vector fue creado.
// POST: Retorna el tamaño del vector.
size_t vector_largo(vector_t *vector) {
    return vector->tam; 
}

// Multiplica cada elemento del vector por el escalar `k`.
// PRE: El vector fue creado y tiene al menos un elemento (vector->tam > 0).
// POST: Modifica el contenido del vector multiplicando cada elemento por `k`.
//       No devuelve ningún valor. La operación es realizada en el mismo vector.
void vector_por_escalar(vector_t *vector, int k) {
    for (size_t i = 0; i < vector->tam; i++) {
        vector->valores[i] = vector->valores[i] * k;
    }
}


// Devuelve un nuevo vector con la suma de los vectores `vector1` y `vector2`.
// PRE: Los vectores fueron creados.
// POST: Devuelve un puntero a un nuevo vector cuyo contenido corresponde a la
//       suma de los vectores. Si los vectores no tienen el mismo tamaño o la
//       solicitud de memoria para crear un nuevo vector falló, devuelve NULL.
vector_t* vector_sumar(vector_t *vector1, vector_t *vector2) {
    vector_t *suma = malloc(sizeof(vector_t));
    if (suma == NULL) {
        return NULL;
    }

    suma->tam = vector1->tam;

    suma->valores = malloc(suma->tam * sizeof(int));
    if (suma->valores == NULL) {
        free(suma);  
        return NULL;
    }

    for (size_t i = 0; i < suma->tam; i++) {
        suma->valores[i] = vector1->valores[i] + vector2->valores[i];
    }

    return suma;
}


// Cambia el tamaño del vector a la cantidad solicitada.
// PRE: El vector fue creado.
// POST: Si la operación fue exitosa, devuelve `true` y el vector tendrá la
//       nueva capacidad especificada. Si el nuevo tamaño es menor que la capacidad
//       del vector actual, se perderán los elementos de los últimos índices para
//       cumplir con la nueva capacidad. Si la solicitud de memoria falló o `nuevo_tam`
//       es 0, devuelve `false`.
bool vector_redimensionar(vector_t *vector, size_t nuevo_tam) {
    if (nuevo_tam == 0) {
        return false;  
    }

    int *nuevos = malloc(nuevo_tam * sizeof(int));
    if (nuevos == NULL) {
        return false; 
    }

    size_t tam = (nuevo_tam < vector->tam) ? nuevo_tam : vector->tam;
    for (size_t i = 0; i < tam; i++) {
        nuevos[i] = vector->valores[i];
    }

    free(vector->valores);

    vector->valores = nuevos;
    vector->tam = nuevo_tam;

    return true;  
}