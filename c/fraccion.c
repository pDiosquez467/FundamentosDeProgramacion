#include <stdio.h>
#include <stdlib.h>
#include "fraccion.h"
#include "gcd.h"

bool fraccion_crear(fraccion_t *f, int num, int den) {
    if (den <= 0) {
        return false;
    }

    f->num = num;
    f->den = den;
    return true;
}

void fraccion_sumar(const fraccion_t *f1, const fraccion_t *f2, fraccion_t *res) {
    int num = f1->num * f2->den + f1->den * f2->num;
    int den = f1->den * f2->den;
    fraccion_crear(res, num, den);
}

void fraccion_mult(const fraccion_t *f1, const fraccion_t *f2, fraccion_t *res) {
    int num = f1->num * f2->num;
    int den = f1->den * f2->den;
    fraccion_crear(res, num, den);
}

void fraccion_imprimir(const fraccion_t *f) {
    if (f->num == 0) {
        printf("0\n");
        return;
    }

    printf("%d/%d\n", f->num, f->den);
}

void fraccion_simplificar(const fraccion_t *f, fraccion_t *simpl) {
    int gcd = _gcd(abs(f->num), f->den);
    int num = f->num / gcd;
    int den = f->den / gcd;
    fraccion_crear(simpl, num, den);
}