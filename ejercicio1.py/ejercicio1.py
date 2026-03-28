class Jugador:
    puntuacion_base = 0

    def __init__(self, nombre_usuario):
        self.nombre_usuario = nombre_usuario
        self.puntos_actuales = Jugador.puntuacion_base

    def ganar_puntos(self, cantidad):
        self.puntos_actuales += cantidad

class JugadorVIP(Jugador):
    def __init__(self, nombre_usuario, multiplicador):
        super().__init__(nombre_usuario)
        self.multiplicador = multiplicador

    def ganar_puntos_vip(self, cantidad):
        puntos_extra = cantidad * self.multiplicador
        self.puntos_actuales += puntos_extra

def filtrar_mejores_jugadores(lista_jugadores, puntaje_minimo):
    # Retorna solo los nombres de quienes cumplen la condición
    return [j.nombre_usuario for j in lista_jugadores if j.puntos_actuales >= puntaje_minimo]


# jugadores
pro_gamer = Jugador("jesus" )
vip_gamer = JugadorVIP("lufy", multiplicador=2)

pro_gamer.ganar_puntos(50)
vip_gamer.ganar_puntos_vip(30) #

ranking = [pro_gamer, vip_gamer]

#Filtrar y mostrar sultados
mejores = filtrar_mejores_jugadores(ranking, 55)

print(f"Puntos de {pro_gamer.nombre_usuario}: {pro_gamer.puntos_actuales}")
print(f"Puntos de {vip_gamer.nombre_usuario}: {vip_gamer.puntos_actuales}")
print(f" Jugdores que superan los 55 puntos: {mejores}")