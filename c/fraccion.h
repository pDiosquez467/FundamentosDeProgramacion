#ifndef FRACCIONES_H
#define FRACCIONES_H

#include <stdbool.h>

typedef struct {
    int num; ///< Numerador de la fracción
    int den; ///< Denominador de la fracción (debe ser > 0)
} fraccion_t;

/**
 * @brief Crea una fracción con el numerador y denominador dados.
 *
 * @param f Puntero a la fracción que se creará.
 * @param num Numerador de la fracción.
 * @param den Denominador de la fracción. Debe ser > 0.
 * @return `true` si la fracción fue creada correctamente, `false` en caso contrario.
 */
bool fraccion_crear(fraccion_t *f, int num, int den);

/**
 * @brief Suma dos fracciones.
 *
 * @param f1 Primera fracción.
 * @param f2 Segunda fracción.
 * @param res Fracción resultante.
 */
void fraccion_sumar(const fraccion_t *f1, const fraccion_t *f2, fraccion_t *res);

/**
 * @brief Multiplica dos fracciones.
 *
 * @param f1 Primera fracción.
 * @param f2 Segunda fracción.
 * @param res Fracción resultante.
 */
void fraccion_mult(const fraccion_t *f1, const fraccion_t *f2, fraccion_t *res);

/**
 * @brief Imprime una fracción en formato num/den.
 *
 * @param f Fracción a imprimir.
 */
void fraccion_imprimir(const fraccion_t *f);

/**
 * @brief Simplifica una fracción.
 *
 * @param f Fracción a simplificar.
 * @param simpl Fracción simplificada.
 */
void fraccion_simplificar(const fraccion_t *f, fraccion_t *simpl);

#endif 
