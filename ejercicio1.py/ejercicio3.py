class Vehiculo:
    costo_por_litro = 1.5

    def __init__(self, matricula, combustible_litros):
        self.matricula = matricula
        self.combustible_litros = combustible_litros
        self.en_ruta = True

    def viajar(self, kilometros):
        consumo = kilometros / 10
        if self.combustible_litros >= consumo:
            self.combustible_litros -= consumo
        else:
            self.combustible_litros = 0
            self.en_ruta = False
            print(f" Vehículo {self.matricula} se quedó sin gasolina.")

class Camion(Vehiculo):
    def __init__(self, matricula, combustible_litros, cargas):
        super().__init__(matricula, combustible_litros)
        self.cargas_entregadas = cargas

    def entregar_carga(self):
        if self.cargas_entregadas:
            entrega = self.cargas_entregadas.pop()
            print(f"Carga '{entrega}' entregada por camión {self.matricula}.")

def simular_jornada(lista_vehiculos, distancia):
    for v in lista_vehiculos:
        v.viajar(distancia)
        # Verificamos
        if isinstance(v, Camion) and v.en_ruta:
            v.entregar_carga()
flota = [
    Camion("Optimus Prime", 50, ["Electrónicos", "armas"]),
    Vehiculo("Batimovil", 5)
]
simular_jornada(flota, 60)