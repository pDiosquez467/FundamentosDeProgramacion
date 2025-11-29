// Definí una estructura que contenga un valor que el usuario tenga que ingresar (puede ser entero, enum, char, cadena) y 
// una cadena con lo que se debe mostrar como mensaje para la opción.
// Implementá una función que reciba un vector con estructuras e imprima un menú.
// Como variante del inciso anterior, la función puede imprimir el menú, leer lo que se ingresa y retornar la opción 
// seleccionada.
// ¿Cómo se debe definir la estructura para poder utilizarla de la siguiente manera?

// struct nombre_struct vector[] = {
//     {1, "Opción primera"}, /* ¡¡ Hardcode !! */
//     {6, "Opción segunda"}, /* ¡¡ Hardcode !! */
//     {0, "Opción quinta"}   /* ¡¡ Hardcode !! */
// };

#include <stdio.h>
#include <stdlib.h>

#include <stdio.h>

typedef struct {
    unsigned int numero;     
    char mensaje[30];          
} opcion_t;

typedef struct {
    opcion_t opciones[3];     
} menu_t;

/**
 * Función que imprime un menú y retorna la opción seleccionada por el usuario.
 * 
 * @param menu Un puntero a la estructura menu_t que contiene las opciones.
 * @return La opción seleccionada por el usuario.
 */
unsigned int imprimir_menu(menu_t *menu) {
    unsigned int seleccion = 0;

    printf("Menú:\n");
    for (size_t i = 0; i < 3; i++) {
        printf("%u. %s\n", menu->opciones[i].numero, menu->opciones[i].mensaje);
    }

    printf("Seleccione una opción: ");
    if (scanf("%u", &seleccion) != 1) {
        printf("Entrada no válida.\n");
        return 0;  
    }

    return seleccion;  
}

int main(void) {
    menu_t menu = {
        {
            {1, "Opción primera"}, 
            {6, "Opción segunda"}, 
            {0, "Opción quinta"}   
        }
    };

    unsigned int seleccion = imprimir_menu(&menu);

    if (seleccion != 0) {
        printf("Seleccionaste la opción: %u\n", seleccion);
    }

    return 0;
}