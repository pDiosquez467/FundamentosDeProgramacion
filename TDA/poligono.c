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
    size_t cantidad_puntos; // Cuantos puntos hay en vertices
    size_t capacidad;       // Cuantos espacios libres me quedan en vertices
} poligono_t;

#define CAPACIDAD_INICIAL 5

poligono_t *poligono_crear()
{
    poligono_t *nuevo = malloc(sizeof(poligono_t));
    if (!nuevo)
        return NULL;

    nuevo->vertices = malloc(sizeof(punto_t) * CAPACIDAD_INICIAL);
    if (!nuevo->vertices)
    {
        free(nuevo);
        return NULL;
    }

    nuevo->capacidad = CAPACIDAD_INICIAL; // 5
    nuevo->cantidad_puntos = 0;
    return nuevo;
}

bool poligono_agregar_punto(poligono_t *poligono, const punto_t *punto)
{
    if (poligono->capacidad <= poligono->cantidad_puntos)
    {
        // Necesito mas memoria
        punto_t *nuevo_vertices = malloc(sizeof(punto_t) * poligono->capacidad * 2);
        if (!nuevo_vertices)
            return false;

        // Copio los puntos
        for (size_t i = 0; i < poligono->cantidad_puntos; i++)
        {
            nuevo_vertices[i].x = poligono->vertices[i].x;
            nuevo_vertices[i].y = poligono->vertices[i].y;
        }
        // vertices viejo (capacidad = capacidad), vertices nuevo (capacidad = 2*cap)
        free(poligono->vertices);
        poligono->vertices = nuevo_vertices;
        poligono->capacidad *= 2;
    }

    // Agregar nuevo punto
    poligono->vertices[poligono->cantidad_puntos].x = punto->x;
    poligono->vertices[poligono->cantidad_puntos].y = punto->y;
    poligono->cantidad_puntos++;
    return true;
}

void poligono_multiplicar_por_escalar(poligono_t *poligono, double factor)
{
    for (size_t i = 0; i < poligono->cantidad_puntos; i++)
    {
        poligono->vertices[i].x *= factor;
        poligono->vertices[i].y *= factor;
    }
}

void poligono_destruir(poligono_t *poligono)
{
    free(poligono->vertices);
    free(poligono);
}
