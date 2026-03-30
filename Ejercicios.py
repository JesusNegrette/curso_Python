# Ejercicio 1 : Sistema de gestión de empleados

from abc import ABC, abstractmethod
import re

class Empleado(ABC):
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base 

    @property
    def salario_base(self):
        return self._salario_base

    @salario_base.setter
    def salario_base(self, valor):
        if valor < 0:
            raise ValueError("El salario no puede ser negativo")
        self._salario_base = valor

    @abstractmethod
    def calcular_salario_neto(self):
        pass

    @staticmethod
    def validar_codigo_empleado(codigo):
        return bool(re.match(r"^EMP-\d{4}$", codigo))

class Gerente(Empleado):
    def calcular_salario_neto(self):
        return self.salario_base * 1.20

class Desarrollador(Empleado):
    def calcular_salario_neto(self):
        return self.salario_base * 1.10

# --- PRUEBA DE EJECUCIÓN ---
if __name__ == "__main__":
    g = Gerente("Carlos", 3000)
    d = Desarrollador("Lucia", 2500)
    
    print(f"Empleado: {g.nombre} | Salario Neto: {g.calcular_salario_neto()}")
    print(f"Empleado: {d.nombre} | Salario Neto: {d.calcular_neto() if hasattr(d, 'calcular_neto') else d.calcular_salario_neto()}")
    print(f"Validacion EMP-1234: {Empleado.validar_codigo_empleado('EMP-1234')}")


# Ejercicio 2 : Ecosistema Smart Home
from abc import ABC, abstractmethod

def verificar_conexion(metodo):
    def envoltura(self, *args, **kwargs):
        if not self.online:
            print(f"Accion abortada: {self.nombre} esta offline")
            return
        return metodo(self, *args, **kwargs)
    return envoltura

class DispositivoInteligente(ABC):
    _total_dispositivos = 0

    def __init__(self, nombre):
        self.nombre = nombre
        self.online = True
        DispositivoInteligente._total_dispositivos += 1

    @classmethod
    def obtener_total_dispositivos(cls):
        return cls._total_dispositivos

    @abstractmethod
    def activar_funcion_principal(self):
        pass

class Termostato(DispositivoInteligente):
    def __init__(self, nombre, temperatura_objetivo):
        super().__init__(nombre)
        self.temperatura_objetivo = temperatura_objetivo

    @property
    def temperatura_objetivo(self):
        return self._temperatura_objetivo

    @temperatura_objetivo.setter
    def temperatura_objetivo(self, valor):
        if 10 <= valor <= 30:
            self._temperatura_objetivo = valor
        else:
            raise ValueError("La temperatura debe estar entre 10 y 30 grados")

    @verificar_conexion
    def activar_funcion_principal(self):
        print(f"Termostato {self.nombre}: Ajustando a {self.temperatura_objetivo}C")

class CamaraSeguridad(DispositivoInteligente):
    @verificar_conexion
    def activar_funcion_principal(self):
        print(f"Camara {self.nombre}: Transmitiendo video en vivo")

# --- PRUEBA DE EJECUCIÓN ---
if __name__ == "__main__":
    t = Termostato("La Sala", 22)
    c = CamaraSeguridad("El patio")
    
    t.activar_funcion_principal()
    
    c.online = False # Simulamos dispositivo desconectado
    c.activar_funcion_principal()
    
    print(f"Total dispositivos registrados: {DispositivoInteligente.obtener_total_dispositivos()}")
