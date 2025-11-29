// Implemente el TDA complejo, con las siguientes primitivas:

//     complejo_t * complejo_crear(double, double);

//     void complejo_destruir(complejo_t *);

//     complejo_t * complejo_copiar(complejo_t *, const complejo_t *);

//     complejo_t * complejo_clonar(const complejo_t *);

//     double complejo_get_real(const complejo_t *);

//     double complejo_get_imag(const complejo_t *);

//     double complejo_set_real(complejo_t *, double);

//     double complejo_set_imag(complejo_t *, double);

//     complejo_t * complejo_conjugar(complejo_t *);

#include <stdlib.h>

// Definición del tipo de dato abstracto complejo_t
typedef struct {
    double re; 
    double im; 
} complejo_t;

/**
 * @brief Crea un número complejo con las partes real e imaginaria especificadas.
 * 
 * @param re La parte real del complejo.
 * @param im La parte imaginaria del complejo.
 * @return Un puntero al complejo creado, o NULL si la asignación falla.
 */
complejo_t *complejo_crear(double re, double im) {
    complejo_t *z = malloc(sizeof(complejo_t));
    if (z == NULL) {
        return NULL;
    }
    z->re = re;
    z->im = im;
    return z;
}

/**
 * @brief Destruye un número complejo liberando su memoria.
 * 
 * @param z Puntero al complejo que se desea destruir.
 */
void complejo_destruir(complejo_t *z) {
    if (z != NULL) {
        free(z);
    }
}

/**
 * @brief Copia los valores de un complejo `w` en `z`.
 * 
 * @param z Puntero al complejo donde se almacenará la copia.
 * @param w Puntero al complejo fuente.
 * @return Un puntero al complejo `z`, o NULL si `z` o `w` es NULL.
 */
complejo_t *complejo_copiar(complejo_t *z, const complejo_t *w) {
    if (z == NULL || w == NULL) {
        return NULL;
    }
    z->re = w->re;
    z->im = w->im;
    return z;
}

/**
 * @brief Crea un clon de un número complejo.
 * 
 * @param z Puntero al complejo que se desea clonar.
 * @return Un puntero al nuevo complejo clonado, o NULL si la asignación falla.
 */
complejo_t *complejo_clonar(const complejo_t *z) {
    if (z == NULL) {
        return NULL;
    }
    complejo_t *w = malloc(sizeof(complejo_t));
    if (w == NULL) {
        return NULL;
    }
    w->re = z->re;
    w->im = z->im;
    return w;
}

/**
 * @brief Obtiene la parte real de un número complejo.
 * 
 * @param z Puntero al complejo.
 * @return La parte real del complejo.
 * @pre El complejo debe estar definido.
 */
double complejo_get_real(const complejo_t *z) {
    return z->re;
}

/**
 * @brief Obtiene la parte imaginaria de un número complejo.
 * 
 * @param z Puntero al complejo.
 * @return La parte imaginaria del complejo.
 * @pre El complejo debe estar definido.
 */
double complejo_get_imag(const complejo_t *z) {
    return z->im;
}

/**
 * @brief Establece la parte real de un número complejo.
 * 
 * @param z Puntero al complejo.
 * @param re El nuevo valor de la parte real.
 */
void complejo_set_real(complejo_t *z, double re) {
    if (z != NULL) {
        z->re = re;
    }
}

/**
 * @brief Establece la parte imaginaria de un número complejo.
 * 
 * @param z Puntero al complejo.
 * @param im El nuevo valor de la parte imaginaria.
 */
void complejo_set_imag(complejo_t *z, double im) {
    if (z != NULL) {
        z->im = im;
    }
}

/**
 * @brief Conjuga un número complejo (invierte el signo de la parte imaginaria).
 * 
 * @param z Puntero al complejo que se va a conjugar.
 * @return Un puntero al complejo conjugado, o NULL si `z` es NULL.
 */
complejo_t *complejo_conjugar(complejo_t *z) {
    if (z == NULL) {
        return NULL;
    }
    z->im = -(z->im);
    return z;
}