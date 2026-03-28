class Dispositivo:
    cantidad_total_registrada = 0

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.encendido = False
        Dispositivo.cantidad_total_registrada += 1

    def cambiar_estado(self):
        self.encendido = not self.encendido

class Telefono(Dispositivo):
    def __init__(self, marca, modelo):
        super().__init__(marca, modelo)
        self.aplicaciones = []

    def instalar_app(self, nombre_app):
        self.aplicaciones.append(nombre_app)

def mostrar_telefonos_encendidos(lista_telefonos):
    print("--- Teléfonos Encendidos ---")
    for t in lista_telefonos:
        if t.encendido:
            print(f"{t.marca} {t.modelo}")

# Prueba 
t1 = Telefono("Apple", "iPhone 15")
t2 = Telefono("Samsung", "S24")
t1.cambiar_estado()
mostrar_telefonos_encendidos([t1, t2])