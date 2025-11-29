/**
 * Calcula el factorial de un número entero de forma iterativa.
 *
 * @param n Un número entero no negativo del cual se desea calcular el factorial.
 * @return El factorial de n.
 */
int fact(int n){
	int f = 1;
	for(int i = 1; i <= n; i++){
		f *= i;
	}
	return f;
}
