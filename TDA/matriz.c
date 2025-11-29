// Implemente el TDA matriz de flotantes en R(FxC) con las siguientes primitivas:

#include <stdlib.h>
#include <stdbool.h>
#include <math.h>

typedef struct {
    size_t filas;
    size_t columnas;
    float *datos; 
} matriz_t;

matriz_t *matriz_crear(size_t filas, size_t columnas) {
    matriz_t *matriz = malloc(sizeof(matriz_t));
    if (matriz == NULL) {
        return NULL;
    }

    matriz->datos = malloc(sizeof(float) * filas * columnas);
    if (matriz->datos == NULL) {
        free(matriz);
        return NULL;
    }

    matriz->filas = filas;
    matriz->columnas = columnas;

    return matriz;
}

void matriz_destruir(matriz_t *matriz){
    if(matriz != NULL){
        if(matriz->datos != NULL){
            free(matriz->datos);
        }
        free(matriz);
    }
}

bool matriz_guardar(matriz_t *matriz, size_t fila, size_t columna, float valor){
    if(matriz == NULL){
        return false;
    }

    if(fila > matriz->filas || columna > matriz->columnas){
        return false;
    }

    size_t pos = fila *matriz->columnas + columna;
    matriz->datos[pos] = valor;

    return true;
}

bool matriz_obtener(const matriz_t *matriz, size_t fila, size_t columna, float *valor){
    if(matriz == NULL){
        *valor = NAN;
        return false;
    }

    if(fila >= matriz->filas || columna >= matriz->columnas){
        *valor = NAN;
        return false;
    }

    size_t pos = fila * matriz->columnas + columna;
    *valor = matriz->datos[pos];

    return true;
}

// void matriz_dimensiones(const matriz_t *, size_t *filas, size_t *columnas);

float matriz_traza(const matriz_t *matriz){
    if(matriz == NULL){
        return NAN;
    }

    float traza = 0.0;

    for (size_t i = 0; i < matriz->filas; i++)
    {   
        for (size_t j = 0; i < matriz->columnas; j++)
        {
            if(i == j){
                traza += matriz->datos[i * matriz->columnas + j];
            }
        }
    }
    
    return traza;

}

//     matriz_t *matriz_transponer(const matriz_t *);

//     matriz_t *matriz_con_columna(const matriz_t *, const float *vector, size_t columna); que dado un vector con largo igual alto de la matriz devuelva una nueva matriz con el vector reemplazando la columna indicada.

//     matriz_t *matriz_sumar(const matriz_t *, const matriz_t *);

//     matriz_t *matriz_multiplicar(const matriz_t *, const matriz_t *);

//     matriz_t *matriz_menor(const matriz_t *, size_t fila, size_t columna); que devuelva una matriz nueva sin la fila y la columna dadas.