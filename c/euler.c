
/**
 * Calcula el factorial de un número entero positivo.
 * 
 * @param n El número entero para calcular su factorial. Debe ser mayor o igual a 0.
 * @return El factorial de n, o 1 si n es 0. Si n es negativo, el resultado no es válido.
 */
int fact(int n) {
    int f = 1;
    for (int i = 1; i <= n; i++) { // Comenzar desde 1 para evitar multiplicar por 0.
        f *= i;
    }
    return f;
}

/**
 * Calcula una aproximación al número de Euler (e).
 * 
 * La aproximación se realiza sumando los primeros n+1 términos de la serie:
 * e ≈ 1 + 1/1! + 1/2! + ... + 1/n!
 * 
 * @param n El número de términos a sumar en la serie.
 * @return La aproximación del número de Euler.
 */
float numero_de_euler(int n) {    
    float e = 0.0;
    for (int i = 0; i <= n; i++) {
        e += 1.0 / fact(i); // Usar 1.0 para forzar la división en punto flotante.
    }
    return e;
}