// Implemente el TDA punto para un punto en

// Utilice, como representación interna, la siguiente definición:

// struct punto {
//     double x;
//     double y;
// };

// Implemente además las siguientes primitivas:

//     punto_t * punto_crear(double, double);

//     void punto_destruir(punto_t *);

//     punto_t * punto_copiar(punto_t *, const punto_t *);

//     punto_t * punto_clonar(const punto_t *);

//     double punto_get_x(const punto_t *);

//     double punto_get_y(const punto_t *);

//     double punto_set_x(punto_t *, double);

//     double punto_set_y(punto_t *, double);

//     punto_t * punto_sumar(punto_t *, const punto_t *);

//     punto_t * punto_restar(punto_t *, const punto_t *);

//     double punto_distancia(const punto_t *, const punto_t *);

//     double punto_norma(const punto_t *);

#include <stdlib.h>
#include <math.h>
#include <limits.h>

typedef struct {
    double x;  // Coordenada X del punto
    double y;  // Coordenada Y del punto
} punto_t;

/**
 * Crea un nuevo punto con las coordenadas proporcionadas.
 * 
 * @param x Coordenada X del nuevo punto.
 * @param y Coordenada Y del nuevo punto.
 * @return Puntero al nuevo punto, o NULL si no se pudo asignar memoria.
 */
punto_t * punto_crear(double x, double y) {
    // Asignar memoria para un punto
    punto_t *p = malloc(sizeof(punto_t));
    if(p == NULL) {
        return NULL;
    }

    p->x = x;
    p->y = y;

    return p;
}

/**
 * Destruye un punto, liberando la memoria asignada.
 * 
 * @param p Puntero al punto a destruir.
 */
void punto_destruir(punto_t *p) {
    if(p == NULL) {
        return;
    }

    free(p);
}

/**
 * Copia las coordenadas de un punto origen a un punto destino.
 * 
 * @param dest Puntero al punto destino.
 * @param orig Puntero al punto origen.
 * @return Puntero al punto destino, o NULL si alguno de los punteros es NULL.
 */
punto_t * punto_copiar(punto_t *dest, const punto_t *orig) {
    if(orig == NULL || dest == NULL) {
        return NULL;
    }

    dest->x = orig->x;
    dest->y = orig->y;

    return dest;
}

/**
 * @brief Obtiene la coordenada X de un punto.
 * 
 * @param p Puntero a un punto de tipo punto_t.
 * @return La coordenada X del punto.
 */
double punto_get_x(const punto_t *p) {
    if (p == NULL) {
        return INT_MIN; 
    }
    return p->x;
}

/**
 * @brief Obtiene la coordenada Y de un punto.
 * 
 * @param p Puntero a un punto de tipo punto_t.
 * @return La coordenada Y del punto.
 */
double punto_get_y(const punto_t *p) {
    if (p != NULL) {
        return INT_MIN; 
    }
    return p->y;
}

/**
 * @brief Establece la coordenada X de un punto.
 * 
 * @param p Puntero a un punto de tipo punto_t.
 * @param x Nuevo valor para la coordenada X.
 */
void punto_set_x(punto_t *p, double x) {
    if (p != NULL) {
        p->x = x;
    }
}

/**
 * @brief Establece la coordenada Y de un punto.
 * 
 * @param p Puntero a un punto de tipo punto_t.
 * @param y Nuevo valor para la coordenada Y.
 */
void punto_set_y(punto_t *p, double y) {
    if (p != NULL) {
        p->y = y;
    }
}

/**
 * @brief Calcula la distancia euclidiana entre dos puntos.
 * 
 * @param p Puntero al primer punto de tipo punto_t.
 * @param q Puntero al segundo punto de tipo punto_t.
 * @return La distancia euclidiana entre los dos puntos.
 */
double punto_distancia(const punto_t *p, const punto_t *q) {
    if (p == NULL || q == NULL) {
        return -1; 
    }
    double dx = p->x - q->x;
    double dy = p->y - q->y;

    return sqrt(pow(dx, 2) + pow(dy, 2));
}

/**
 * @brief Calcula la norma (distancia desde el origen) de un punto.
 * 
 * @param p Puntero a un punto de tipo punto_t.
 * @return La distancia desde el origen (0, 0) hasta el punto.
 */
double punto_norma(const punto_t *p) {
    if (p == NULL) {
        return -1; 
    }
    punto_t origen = {0.0, 0.0};
    return punto_distancia(p, &origen);
}

/**
 * @brief Suma las coordenadas de dos puntos y almacena el resultado en el primer punto.
 * 
 * @param p Puntero al primer punto de tipo punto_t donde se almacenará el resultado.
 * @param q Puntero al segundo punto de tipo punto_t que se sumará al primer punto.
 * @return Un puntero al primer punto, que contiene la suma de las coordenadas.
 */
punto_t *punto_sumar(punto_t *p, const punto_t *q) {
    if (p == NULL || q == NULL) {
        return NULL;
    }
    
    p->x += q->x;
    p->y += q->y;

    return p;
}

/**
 * @brief Resta las coordenadas de un punto `q` del punto `p` y almacena el resultado en `p`.
 * 
 * @param p Puntero al primer punto de tipo punto_t donde se almacenará el resultado.
 * @param q Puntero al segundo punto de tipo punto_t que se restará del primer punto.
 * @return Un puntero al primer punto, que contiene la diferencia de las coordenadas.
 */
punto_t *punto_restar(punto_t *p, const punto_t *q) {
    if (p == NULL || q == NULL) {
        return NULL;
    }

    p->x -= q->x;
    p->y -= q->y;

    return p;
}

#include <stdlib.h>

/**
 * @brief Crea una copia en memoria dinámica de un punto dado.
 * 
 * @param p Puntero a un punto de tipo punto_t que se desea clonar.
 * @return Un puntero al nuevo punto que es una copia de `p`, o NULL si la asignación falla o `p` es NULL.
 */
punto_t *punto_clonar(const punto_t *p) {
    if (p == NULL) {
        return NULL;
    }

    punto_t *q = malloc(sizeof(punto_t));
    if (q == NULL) {
        return NULL;
    }

    q->x = p->x;
    q->y = p->y;

    return q;
}
