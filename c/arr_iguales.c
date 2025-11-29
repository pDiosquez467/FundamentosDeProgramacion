// Implementar una función que reciba 2 vectores y sus longitudes, y retorne un valor booleano, por la interfaz,
// si los vectores son iguales.

#include <string.h>
#include <stdbool.h> 

bool son_iguales(const void* arr1, const void* arr2, size_t len1, size_t len2, size_t element_size) {
    if (len1 != len2) {
        return false;
    }
    return memcmp(arr1, arr2, len1 * element_size) == 0;
}