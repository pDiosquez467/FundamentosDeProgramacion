#include <stdio.h>

void imprimir_piramide(size_t n){
	for(size_t i = 0; i < n; i++){
		for(size_t j = 0; j <= i; j++){
			printf("%zu", i+1);
		}
		printf("\n");
	}
}

int main(void){
	imprimir_piramide(5);
	return 0;
}
