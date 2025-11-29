// Implementá una función que reciba una cadena y retorne una copia de la misma, utilizando memoria dinámica, por el
// nombre. Si por algún motivo no se puede, retornar NULL.
// Ahora implementá una función equivalente, pero en vez de retornar la copia por el nombre, que lo haga por la
// interfaz, mientras que por el nombre retorna un estado, bool, indicando el resultado de la operación.

#include <string.h>
#include <stdbool.h>

/**
 * @brief Copia una cadena de caracteres en una nueva ubicación de memoria dinámica.
 *
 * Esta función recibe una cadena de caracteres (const char *) y retorna una copia de la misma,
 * almacenada en memoria dinámica. Si por algún motivo no es posible asignar la memoria,
 * la función retorna NULL.
 *
 * @param s Puntero a la cadena de caracteres original que se desea copiar.
 *          Debe ser una cadena terminada en '\0'.
 * @return char* Puntero a la nueva cadena de caracteres copiada en memoria dinámica,
 *         o NULL si la asignación de memoria falla o si `s` es NULL.
 *
 * @note Es responsabilidad del usuario liberar la memoria asignada con `free()` 
 *       cuando ya no se necesite la cadena copiada.
 */
char *str_cpy(const char *s) {
    if (s == NULL) {
        return NULL; 
    }

    char *v = malloc(strlen(s) + 1);
    if (v == NULL) {
        return NULL;
    }

    size_t i = 0;
    for (; s[i] != '\0'; i++) {
        v[i] = s[i];
    }
    
    v[i] = '\0'; 
    return v;
}


/**
 * @brief Copia una cadena de caracteres en una ubicación de memoria prealocada, indicando el resultado.
 *
 * Esta función copia el contenido de una cadena de caracteres `s` en la ubicación de memoria `v`, que debe
 * estar prealocada con suficiente espacio. Si la operación es exitosa, la función retorna `true`, de lo contrario,
 * retorna `false` si `v` no tiene espacio suficiente para la copia.
 *
 * @param s Puntero a la cadena de caracteres original que se desea copiar. Debe ser una cadena terminada en '\0'.
 * @param v Puntero a la ubicación de memoria prealocada donde se copiará la cadena. Debe tener suficiente espacio
 *          para la copia, incluyendo el carácter nulo de terminación.
 * @param v_size Tamaño de la memoria prealocada para `v` (en bytes).
 * @return bool `true` si la copia fue exitosa, `false` si `v` no tiene suficiente espacio.
 *
 * @note La función no asigna memoria, `v` debe ser prealocada antes de llamar a esta función.
 */
bool str_cpy_(const char *s, char *v, size_t v_size) {
    size_t s_len = 0;
    while (s[s_len] != '\0') {
        s_len++;
    }

    if (s_len + 1 > v_size) {
        return false;
    }

    size_t i = 0;
    for (; s[i] != '\0'; i++) {
        v[i] = s[i];
    }
    
    v[i] = '\0'; 
    return true;
}
