# Escribir la clase Partido, que recibe en el constructor dos cadenas que corresponden al nombre del equipo local y el visitante (en ese orden). Además, tiene los siguientes métodos:

#     cargar_resultado: Recibe dos números enteros, que corresponden a los goles convertidos por el local y el visitante (en ese orden).
#     obtener_ganador: Devuelve el nombre del equipo ganador, o None si hubo un empate.
#     obtener_perdedor: Similar a obtener_ganador, pero devuelve el perdedor o None.

# Escribir la clase Liga, que tiene los siguientes métodos:

#     cargar_partido: Recibe un objeto de clase Partido, y guarda los datos necesarios.
#     obtener_campeon: Devuelve una cadena con el nombre del equipo que más puntos tiene. Si hay varios equipos que tengan el puntaje máximo, devolver el nombre de cualquiera ellos. Se otorgan 3 puntos por partido ganado, 1 por partido empatado y 0 por partido perdido. Este método debe ser lo más eficiente posible.

class Partido:
    def __init__(self, local: str, visitante: str) -> None:
        """
        Inicializa un partido con los nombres de los equipos local y visitante.
        """
        self.local = local
        self.visitante = visitante
        self.resultado = [0, 0]  # [goles_local, goles_visitante]

    def cargar_resultado(self, goles_local: int, goles_visitante: int) -> None:
        """
        Registra el resultado del partido.
        Pre:
            - Ambos, 'goles_local' y 'goles_visitante' deben ser números enteros no negativos.
        """
        if goles_local >= 0 and goles_visitante >= 0:
            self.resultado = [goles_local, goles_visitante]
        else:
            raise ValueError("Los goles deben ser números enteros no negativos.")
        

    def obtener_ganador(self) -> str:
        """
        Determina el ganador del partido. Si el partido termina en empate, retorna None.
        """
        goles_loc, goles_visit = self.resultado
        if goles_loc > goles_visit:
            return self.local
        elif goles_loc < goles_visit:
            return self.visitante
        return None 

    def obtener_perdedor(self) -> str:
        """
        Determina el perdedor del partido. Si el partido termina en empate, retorna None.
        """
        ganador = self.obtener_ganador()
        if ganador == self.local:
            return self.visitante
        elif ganador == self.visitante:
            return self.local
        return None  


class Liga:
    def __init__(self) -> None:
        """
        Inicializa una liga con un diccionario vacío para almacenar los puntos de los equipos.
        """
        self.equipos = {}  # {nombre_equipo: puntos}

    def cargar_partido(self, partido: Partido) -> None:
        """
        Registra un partido en la liga y actualiza los puntos de los equipos involucrados.

        Puntos Asignados:
            - 3 puntos al equipo ganador.
            - 1 punto a cada equipo en caso de empate.
        """
        ganador = partido.obtener_ganador()
        if ganador is None:
            self.equipos[partido.local] = self.equipos.get(partido.local, 0) + 1
            self.equipos[partido.visitante] = self.equipos.get(partido.visitante, 0) + 1
        else:
            self.equipos[ganador] = self.equipos.get(ganador, 0) + 3

    def obtener_campeon(self) -> str:
        """
        Determina el campeón de la liga basado en los puntos acumulados.
        """
        if not self.equipos:
            return None  # Liga sin equipos

        campeon = None
        puntaje_maximo = None

        for equipo, puntaje in self.equipos.items():
            if campeon is None:
                campeon = equipo
                puntaje_maximo = puntaje

            if puntaje > puntaje_maximo:
                campeon = equipo
                puntaje_maximo = puntaje

        return campeon