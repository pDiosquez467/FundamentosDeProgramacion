// Implemente el TDA cadena, con las siguientes primitivas:

//     cadena_t * cadena_crear(const char *);

//     void cadena_destruir(cadena_t *);

//     cadena_t * cadena_copiar(cadena_t *, const cadena_t *);

//     cadena_t * cadena_clonar(const cadena_t *);

//     cadena_t * cadena_concatenar(cadena_t *, const cadena_t *);

//     cadena_t * cadena_strcpy(cadena_t *, const char *);

//     cadena_t * cadena_strcat(cadena_t *, const char *);

#include <stdlib.h>

/**
 * @struct cadena_t
 * @brief Tipo de dato abstracto que representa una cadena de caracteres.
 */
typedef struct {
    char *s; /**< Puntero a la cadena de caracteres. */
} cadena_t;

/**
 * @brief Crea una nueva cadena de caracteres a partir de una cadena dada.
 * 
 * @param s Cadena de caracteres con la que se inicializa la nueva cadena.
 * @return Un puntero al nuevo objeto `cadena_t`, o NULL si hay un error.
 */
cadena_t * cadena_crear(const char *s) {
    if (s == NULL) {
        return NULL;  // Si la cadena de entrada es NULL, retornar NULL.
    }

    // Asignar memoria para el objeto cadena_t
    cadena_t *cad = malloc(sizeof(cadena_t));
    if (cad == NULL) {
        return NULL;  // Si no se puede asignar memoria, retornar NULL.
    }

    // Calcular la longitud de la cadena de entrada.
    size_t len = 0;
    while (s[len] != '\0') {
        len++;
    }

    // Asignar memoria para almacenar la cadena
    cad->s = malloc(len + 1);
    if (cad->s == NULL) {
        free(cad);
        return NULL;  // Liberar memoria y retornar NULL si no se puede asignar memoria para la cadena.
    }

    // Copiar la cadena a la memoria asignada
    for (size_t i = 0; i < len; i++) {
        cad->s[i] = s[i];
    }
    cad->s[len] = '\0';  // Asegurarse de terminar la cadena con el carácter nulo.

    return cad;  // Retornar el objeto `cadena_t` creado.
}

/**
 * @brief Destruye un objeto de tipo `cadena_t`, liberando su memoria.
 * 
 * @param cad Puntero al objeto `cadena_t` que se desea destruir.
 */
void cadena_destruir(cadena_t *cad) {
    if (cad != NULL) {
        free(cad->s);  // Liberar la memoria de la cadena.
        free(cad);  // Liberar la memoria del objeto `cadena_t`.
    }
}

/**
 * @brief Copia una cadena de caracteres de un objeto `cadena_t` a otro.
 * 
 * @param cp Puntero al objeto `cadena_t` que recibirá la copia.
 * @param cad Puntero al objeto `cadena_t` que se copiará.
 * @return El puntero `cp` con la cadena copiada, o NULL si hay un error.
 */
cadena_t * cadena_copiar(cadena_t *cp, const cadena_t *cad) {
    if (cp == NULL || cad == NULL) {
        return NULL;  // Retornar NULL si alguno de los punteros es NULL.
    }

    // Calcular la longitud de la cadena a copiar.
    size_t len = 0;
    while (cad->s[len] != '\0') {
        len++;
    }

    // Liberar la memoria de la cadena en `cp`, si ya existe.
    if (cp->s != NULL) {
        free(cp->s);
    }

    // Asignar memoria para la nueva cadena en `cp`.
    cp->s = malloc(len + 1);
    if (cp->s == NULL) {
        return NULL;  // Si no se puede asignar memoria, retornar NULL.
    }

    // Copiar la cadena de `cad` a `cp`.
    for (size_t i = 0; i < len; i++) {
        cp->s[i] = cad->s[i];
    }
    cp->s[len] = '\0';  // Asegurarse de que la cadena copiada termine con nulo.

    return cp;  // Retornar el objeto `cp` con la cadena copiada.
}

/**
 * @brief Clona un objeto `cadena_t`, creando una nueva instancia con los mismos datos.
 * 
 * @param cad Puntero al objeto `cadena_t` que se clonará.
 * @return Un puntero a un nuevo objeto `cadena_t` que es una copia de `cad`, o NULL si hay un error.
 */
cadena_t * cadena_clonar(const cadena_t *cad) {
    if (cad == NULL) {
        return NULL;  // Retornar NULL si el objeto de entrada es NULL.
    }

    // Crear un nuevo objeto `cadena_t`.
    cadena_t *clon = malloc(sizeof(cadena_t));
    if (clon == NULL) {
        return NULL;  // Retornar NULL si no se puede asignar memoria para el objeto.
    }

    // Calcular la longitud de la cadena en `cad`.
    size_t len = 0;
    while (cad->s[len] != '\0') {
        len++;
    }

    // Asignar memoria para la cadena clonada.
    clon->s = malloc(len + 1);
    if (clon->s == NULL) {
        free(clon);
        return NULL;  // Liberar memoria y retornar NULL si no se puede asignar memoria para la cadena.
    }

    // Copiar la cadena de `cad` al objeto clon.
    for (size_t i = 0; i < len; i++) {
        clon->s[i] = cad->s[i];
    }
    clon->s[len] = '\0';  // Asegurarse de terminar la cadena clonada con el carácter nulo.

    return clon;  // Retornar el objeto clon.
}

/**
 * @brief Concatena dos objetos `cadena_t` y almacena el resultado en el primero.
 * 
 * @param cad1 Puntero al primer objeto `cadena_t`, que será modificado con la concatenación.
 * @param cad2 Puntero al segundo objeto `cadena_t`, que se añadirá a `cad1`.
 * @return El puntero `cad1` con la cadena concatenada, o NULL si hay un error.
 */
cadena_t * cadena_concatenar(cadena_t *cad1, const cadena_t *cad2) {
    if (cad1 == NULL || cad2 == NULL) {
        return NULL;  // Retornar NULL si alguno de los punteros es NULL.
    }

    // Calcular la longitud de ambas cadenas.
    size_t len1 = 0, len2 = 0;
    while (cad1->s[len1] != '\0') {
        len1++;
    }
    while (cad2->s[len2] != '\0') {
        len2++;
    }

    // Asignar memoria para la cadena concatenada.
    char *nueva = malloc(len1 + len2 + 1);  // +1 para el carácter nulo
    if (nueva == NULL) {
        return NULL;  // Si no se puede asignar memoria, retornar NULL.
    }

    // Copiar la primera cadena a la nueva cadena.
    for (size_t i = 0; i < len1; i++) {
        nueva[i] = cad1->s[i];
    }

    // Copiar la segunda cadena a la nueva cadena.
    for (size_t i = 0; i < len2; i++) {
        nueva[len1 + i] = cad2->s[i];
    }

    nueva[len1 + len2] = '\0';  // Asegurarse de que la cadena concatenada termine con nulo.

    // Liberar la memoria de la cadena original en `cad1` y asignar la nueva cadena concatenada.
    free(cad1->s);
    cad1->s = nueva;

    return cad1;  // Retornar `cad1` con la cadena concatenada.
}

/**
 * @brief Copia una nueva cadena de caracteres en un objeto `cadena_t`.
 * 
 * @param cad Puntero al objeto `cadena_t` que se modificará con la nueva cadena.
 * @param s Cadena de caracteres que se copiará en `cad`.
 * @return El puntero `cad` con la nueva cadena copiada, o NULL si hay un error.
 */
cadena_t * cadena_strcpy(cadena_t *cad, const char *s) {
    if (cad == NULL || s == NULL) {
        return NULL;  // Retornar NULL si alguno de los punteros es NULL.
    }

    // Calcular la longitud de la cadena `s`.
    size_t len = 0;
    while (s[len] != '\0') {
        len++;
    }

    // Liberar la memoria de la cadena anterior en `cad`, si existe.
    free(cad->s);

    // Asignar memoria para la nueva cadena.
    cad->s = malloc(len + 1);
    if (cad->s == NULL) {
        return NULL;  // Si no se puede asignar memoria, retornar NULL.
    }

    // Copiar la cadena `s` a `cad`.
    for (size_t i = 0; i < len; i++) {
        cad->s[i] = s[i];
    }
    cad->s[len] = '\0';  // Asegurarse de que la cadena termine con el carácter nulo.

    return cad;  // Retornar `cad` con la nueva cadena copiada.
}

/**
 * @brief Concatena una cadena de caracteres a un objeto `cadena_t`.
 * 
 * @param cad Puntero al objeto `cadena_t` que se modificará con la concatenación.
 * @param s Cadena de caracteres que se añadirá a `cad`.
 * @return El puntero `cad` con la cadena concatenada, o NULL si hay un error.
 */
cadena_t * cadena_strcat(cadena_t *cad, const char *s) {
    if (cad == NULL || s == NULL) {
        return NULL;  // Retornar NULL si alguno de los punteros es NULL.
    }

    // Calcular las longitudes de ambas cadenas.
    size_t len1 = 0, len2 = 0;
    while (cad->s[len1] != '\0') {
        len1++;
    }
    while (s[len2] != '\0') {
        len2++;
    }

    // Asignar memoria para la cadena concatenada.
    char *nueva = malloc(len1 + len2 + 1);  // +1 para el carácter nulo.
    if (nueva == NULL) {
        return NULL;  // Si no se puede asignar memoria, retornar NULL.
    }

    // Copiar la cadena existente en `cad` a la nueva cadena.
    for (size_t i = 0; i < len1; i++) {
        nueva[i] = cad->s[i];
    }

    // Copiar la nueva cadena `s` a la nueva cadena.
    for (size_t i = 0; i < len2; i++) {
        nueva[len1 + i] = s[i];
    }

    nueva[len1 + len2] = '\0';  // Asegurarse de que la cadena termine con el carácter nulo.

    // Liberar la memoria de la cadena original y asignar la nueva cadena concatenada.
    free(cad->s);
    cad->s = nueva;

    return cad;  // Retornar `cad` con la cadena concatenada.
}
