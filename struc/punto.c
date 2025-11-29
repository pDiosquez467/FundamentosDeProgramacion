// Definí una estructura punto que contenga las coordenadas de un punto en R2.

// Implementá una función que reciba dos estructuras punto y calcule la distancia euclídea entre ambos puntos. 

#include <math.h>
#include <stdio.h>

// Definición de la estructura que representa un punto en el plano cartesiano.
typedef struct {
    float x;  
    float y;  
} punto_t;

/**
 * @brief Calcula la distancia euclidiana entre dos puntos en el plano cartesiano.
 *
 * @param p Punto 1, representado por las coordenadas `(p.x, p.y)`.
 * @param q Punto 2, representado por las coordenadas `(q.x, q.y)`.
 * @return La distancia entre los puntos `p` y `q`.
 */
float distancia(punto_t p, punto_t q) {
    float dx = p.x - q.x;
    float dy = p.y - q.y;

    return sqrt(pow(dx, 2) + pow(dy, 2));
}


int main(void) {
    punto_t p = {1.0, 3.2};
    punto_t q = {4.1, 1.0};

    printf("Distancia: %f\n", distancia(p, q));

    return 0;
}