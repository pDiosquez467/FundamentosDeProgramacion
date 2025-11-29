# Suponiendo que se cuenta con la clase Vaca con el método sondear() que se comporta según el siguiente ejemplo:

# >>> vaca = Vaca()
# >>> vaca.sondear()
# >>> "Muuuuu!"

# Implementar la clase Ovni que cumpla el siguiente comportamiento:

# >>> ovni = Ovni(“Stargazer”)                  >>> ovni.abducir(Vaca())
# >>> print(ovni)                               EstacionDeSondeoOcupadaError
# "Nave Stargazer (estación de sondeo vacía)"   >>> ovni.sondear()
# >>> ovni.sondear()                            "Sondeando... ‘Muuuuu!’... Ups, el sujeto explotó"
# EstacionDeSondeoVaciaError                    >>> print(ovni)
# >>> ovni.abducir(Vaca())                      "Nave Stargazer (estación de sondeo vacía)"
# >>> print(ovni)
# "Nave Stargazer (estación de sondeo ocupada)"

# Nota: Suponer que las excepciones EstacionDeSondeoVaciaError y EstacionDeSondeoOcupadaError ya existen.
