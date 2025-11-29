#include "vector.h"

vector_t *vector_crear(size_t tam) {
    if(tam == 0){
        return NULL;
    }
    vector_t* vector = malloc(sizeof(vector_t));
    if(vector == NULL){
        return NULL;
    }
    vector -> valores = malloc(sizeof(int) * tam);
    if(vector -> valores == NULL){
        free(vector);
        return NULL;
    }
    vector -> tam = tam;
    return vector;
}

void vector_destruir(vector_t* vector) {
    free(vector -> valores);
    free(vector);
}

bool vector_guardar(vector_t *vector, size_t pos, int valor) {
    if(pos >= vector -> tam){
        return false;
    }
    vector -> valores[pos] = valor;
    return true;
}

bool vector_obtener(vector_t *vector, size_t pos, int *valor) {
    if (pos >= vector -> tam || valor == NULL) {
        return false;
    }
    *valor = vector -> valores[pos];
    return true;
}

size_t vector_largo(vector_t *vector) {
    return vector -> tam;
}

void vector_por_escalar(vector_t *vector, int k) {
    for (size_t i = 0; i < vector->tam; i++) {
        vector -> valores[i] = vector -> valores[i] * k;
    }
}

vector_t* vector_sumar(vector_t *vector1, vector_t *vector2) {
    if(vector1 -> tam != vector2 -> tam){
        return NULL;
    }
    vector_t* vector_suma = malloc(sizeof(vector_t));
    if(vector_suma == NULL){
        return NULL;
    }
    vector_suma -> valores = malloc(sizeof(int) * vector1 -> tam);
    if(vector_suma -> valores == NULL){
        free(vector_suma);
        return NULL;
    }
    vector_suma -> tam = vector1 -> tam;
    for (size_t i = 0; i < vector_suma -> tam; i++)
    {
        vector_suma -> valores[i] = vector1 -> valores[i] + vector2 -> valores[i];
    }
    return vector_suma;
}

bool vector_redimensionar(vector_t *vector, size_t nuevo_tam) {
    if(nuevo_tam == 0){
        return false;
    }
    int* nuevos = malloc(sizeof(int) * nuevo_tam);
    if(nuevos == NULL){
        return false;
    }
    size_t min = nuevo_tam < vector -> tam ? nuevo_tam : vector -> tam;
    for (size_t i = 0; i < min; i++)
    {
        nuevos[i] = vector -> valores[i];
    }
    free(vector -> valores);
    vector -> valores = nuevos;
    vector -> tam = nuevo_tam;
    return true;
}
