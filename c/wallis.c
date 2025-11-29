/**
 * Calcula una aproximación a π utilizando el producto de Wallis.
 * 
 * El producto de Wallis es una aproximación para π dada por:
 * π/2 ≈ (2/1) * (2/3) * (4/3) * (4/5) * ... * ((2n)/(2n-1)) * ((2n)/(2n+1))
 * 
 * @param n El número de términos del producto a utilizar en la aproximación.
 * @return La aproximación de π calculada mediante el producto de Wallis.
 */
double numero_de_wallis(int n) {
    double w = 1.0; 
    for (int i = 1; i <= n; i++) {
        double numerador = 2.0 * i;
        double termino = (numerador / (numerador - 1)) * (numerador / (numerador + 1));
        w *= termino;
    }

    return w * 2.0; // Multiplicar por 2 para aproximar π.
}