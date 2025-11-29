# Se pide implementar una clase Semaforo con tres luces (roja, amarilla y verde) y el siguiente comportamiento:

#     Al instanciar la clase se debe ver la luz roja prendida.​

#     Debe tener un metodo siguiente para apagar la luz actual y encender la siguiente (el orden de encendido de las luces es roja->amarilla->verde->roja->amarilla->...)

#     Debe tener un metodo apagar que apague el semaforo. En un semaforo apagado todas las luces estan apagadas y no se puede encender ninguna. Si se intenta usar el metodo siguiente mientras el semaforo esta apagado se debe lanzar una excepcion del tipo ValueError.

#     Debe tener un metodo encender que encienda el semaforo. Al encender el semaforo el estado de las luces debe ser el mismo que tenia antes de apagarlo.

#     Al imprimir una instancia de la clase semaforo, debe mostrar qué luz esta prendida. Si el semaforo esta apagado, debe mostrar que esta apagado.

# La representacion interna de la clase es a criterio pero debe ser acorde al comportamiento y no agregar complejidad.

class Semaforo:
    """
    Clase que representa un semáforo con tres luces: roja, amarilla y verde.

    El semáforo comienza con la luz roja encendida. Permite cambiar de luz,
    apagarlo y encenderlo.
    """

    def __init__(self):
        """
        Inicializa el semáforo.

        Al instanciar la clase, el semáforo comienza con la luz roja encendida.
        """
        self.luces = ['Rojo', 'Amarillo', 'Verde']
        self.estado_actual = 0  # Índice de la luz encendida (0: Rojo)
        self.apagado = False    # Estado del semáforo (encendido o apagado)

    def siguiente(self):
        """
        Cambia al siguiente estado del semáforo.

        Si el semáforo está apagado, lanza una excepción ValueError.
        """
        if self.apagado:
            raise ValueError('El semáforo está apagado')

        # Cambia al siguiente estado
        self.estado_actual = (self.estado_actual + 1) % 3

    def apagar(self):
        """
        Apaga el semáforo.

        Al apagar el semáforo, todas las luces quedan apagadas.
        """
        self.apagado = True

    def encender(self):
        """
        Enciende el semáforo.

        Al encender el semáforo, las luces mantienen el estado que tenían
        antes de ser apagadas.
        """
        self.apagado = False

    def __str__(self) -> str:
        """
        Retorna una representación en cadena del estado del semáforo.
        """
        if self.apagado:
            return 'Semáforo apagado'
        
        return f'{self.luces[self.estado_actual]}'
