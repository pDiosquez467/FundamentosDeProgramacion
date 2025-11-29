// Queremos definir TDA Poligono
// - dos estructuras: punto, poligono
// - crear, destruir, multiplicar por escalar, agregar punto
// opcion a: "crear" recibe los puntos que lo conforman
// opcion b: "crear" lo crea vacio, y "agregar punto" le va a agregando puntos
#include <stdlib.h>
#include <stdbool.h>

typedef struct punto
{
    double x;
    double y;
} punto_t;

typedef struct poligono
{
    punto_t *vertices;
    size_t cantidad_puntos; 
    size_t capacidad;     
} poligono_t;

poligono_t *poligono_crear(size_t capacidad){
	poligono_t *poligono = malloc(sizeof(poligono_t));
	if(poligono == NULL){
		return NULL;
	}
	poligono->vertices = malloc(capacidad * sizeof(punto_t));
	if(poligono->vertices == NULL){
		free(poligono);
		return NULL;	
	}
	poligono->capacidad = capacidad;
	poligono->cantidad_puntos = 0;
	return poligono;
}

void poligono_destruir(poligono_t *poligono){
	free(poligono->vertices);
	free(poligono);
}

void poligono_multiplicar_escalar(poligono_t *poligono, int factor){
	for(size_t i = 0; i < poligono->cantidad_puntos; i++){
		poligono->vertices[i].x *= factor;
		poligono->vertices[i].y *= factor;
	}
}

bool poligono_agregar_punto(poligono_t *poligono, const punto_t *punto){
	if(poligono->cantidad_puntos == poligono->capacidad){
		punto_t *nuevos = malloc(2 * poligono->capacidad * sizeof(punto_t));
		if(nuevos == NULL){
			return false;
		}
		for(size_t i = 0; i < poligono->cantidad_puntos; i++){
			nuevos[i].x = poligono->vertices[i].x;
			nuevos[i].y = poligono->vertices[i].y;
		}

		free(poligono->vertices);
		
		poligono->capacidad = 2 * poligono->capacidad;
		poligono->vertices = nuevos;
	}

	poligono->vertices[poligono->cantidad_puntos].x = punto->x;
	poligono->vertices[poligono->cantidad_puntos].y = punto->y;
	poligono->cantidad_puntos++;
	return true;
}
