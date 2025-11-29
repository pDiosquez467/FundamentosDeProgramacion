/**
 * @brief Calcula el factorial de un número entero no negativo.
 *
 * Esta función recibe un número entero no negativo y devuelve el 
 * factorial de ese número. El factorial de un número n se define 
 * como el producto de todos los enteros positivos desde 1 hasta n.
 * Por convención, el factorial de 0 es 1.
 *
 * @param n Número entero no negativo cuyo factorial se desea calcular.
 * @return El factorial del número n.
 * 
 * @note Se debe asegurar que n sea un número entero no negativo. 
 * Si n es negativo, el comportamiento de la función es indefinido.
 *
 * @example
 * int result = factorial(5); // result será 120
 */
int factorial(int n) {
    if(n == 0){
        return 1;
    }
    return factorial(n-1) * n;
}
