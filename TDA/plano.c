#include <stdlib.h>
#include <stdbool.h>

/**
 * @brief Representa un punto en un plano 2D.
 */
typedef struct {
    double x; 
    double y; 
} punto_t;

/**
 * @brief Representa un plano que contiene múltiples puntos en un arreglo dinámico.
 */
typedef struct {
    punto_t *puntos;  
    size_t cantidad;   
    size_t capacidad;   
} plano_t;

/**
 * @brief Crea un plano con una capacidad inicial especificada.
 *
 * @param capacidad Capacidad máxima inicial del plano.
 * @return Un puntero a un nuevo plano o `NULL` si ocurre un error en la asignación.
 *         Si `capacidad` es 0, se retorna `NULL`.
 */
plano_t *plano_crear(size_t capacidad) {
    if (capacidad == 0) {
        return NULL;
    }

    plano_t *plano = malloc(sizeof(plano_t));
    if (plano == NULL) {
        return NULL;
    }

    plano->puntos = malloc(sizeof(punto_t) * capacidad);
    if (plano->puntos == NULL) {
        free(plano);
        return NULL;
    }

    plano->capacidad = capacidad;
    plano->cantidad = 0;

    return plano;
}

/**
 * @brief Destruye un plano y libera toda la memoria asociada.
 *
 * @param plano Puntero al plano a destruir. Si es `NULL`, no hace nada.
 */
void plano_destruir(plano_t *plano) {
    if (plano != NULL) {
        free(plano->puntos);
        free(plano);
    }
}

/**
 * @brief Agrega un nuevo punto al plano.
 *
 * @param plano Puntero al plano donde se agregará el punto.
 * @param x Coordenada X del nuevo punto.
 * @param y Coordenada Y del nuevo punto.
 * @return `true` si el punto se agregó exitosamente, `false` si el plano está lleno o es `NULL`.
 *
 * @note Si el plano alcanza su capacidad máxima, esta función podría redimensionar automáticamente
 *       el arreglo dinámico para acomodar más puntos.
 */
bool agregar_plano(plano_t *plano, double x, double y) {
    if (plano == NULL) {
        return false;
    }

    if (plano->cantidad == plano->capacidad) {
        size_t nueva_capacidad = plano->capacidad * 2;
        punto_t *nuevos_puntos = realloc(plano->puntos, sizeof(punto_t) * nueva_capacidad);
        if (nuevos_puntos == NULL) {
            return false; 
        }

        plano->puntos = nuevos_puntos;
        plano->capacidad = nueva_capacidad;
    }

    plano->puntos[plano->cantidad++] = (punto_t){x, y};

    return true;
}