#1. Escribe un programa que muestre tu nombre en la pantalla.

print("Jesus Negrette")



#2. Crea un programa que calcule y muestre el resultado de sumar 10 + 20.

numero1 = 10
numero2 = 20

resultado = numero1 + numero2

print(f"{numero1} + {numero2} = {resultado}")

#3. Escribe un programa que pregunte al usuario su nombre y luego lo salude con un "Hola, [nombre]".

nombre = input("Cual es tu nombre? ")
print("Hola, " + nombre)

#4. Crea un programa que muestre tu comida favorita en la pantalla.

print("Pescado frito")

#5. Escribe un programa que reste 5 a 15 y muestre el resultado.

numero1 = 15
numero2 = 5

resultado = numero1 - numero2

print(f"{numero1} - {numero2} = {resultado}")

#6. Crea un programa que pregunte al usuario cuántos años tiene y muestre el número en pantalla.

edad = input("Cual es tu edad? ")

print(edad)

#7. Escribe un programa que muestre en pantalla el nombre de tu mascota o, si no tienes, el de una mascota que te gustaría tener.

print("Tengo una mascota llamada Luna")

#8. Crea un programa que multiplique 3 por 4 y muestre el resultado.

numero1 = 3
numero2 = 4

resultado = numero1 * numero2

print(f"{numero1} * {numero2} = {resultado}")

#9. Escribe un programa que pregunte al usuario cuál es su color favorito y responda "¡Qué buen gusto! El [color] es genial."

color = input("Cual es tu color favorito? ")
print(" El " + color + " es un gran colot.")

#10. Crea un programa que muestre la letra de tu canción favorita.
 
import time

class ReproductorMusical:
    def __init__(self, artista):
        self.artista = artista
        self.__canciones = {}

    def agregar_cancion(self, titulo, letra):
        self.__canciones[titulo] = letra.strip().split('\n')

    def reproducir(self, titulo):
        if titulo in self.__canciones:
            print(f"REPRODUCIENDO: {titulo}\nARTISTA: {self.artista}\n")
            for linea in self.__canciones[titulo]:
                print(linea.strip())
                time.sleep(1.5)
            print("\nFin")

mi_reproductor = ReproductorMusical("Paulo Londra")

letra_forever_alone = """
Forever alone (O-O-Ovy On The Drums)
Forever alone

Sigo pensando en qué les puedo contestar
Cuando me preguntan de cómo soy en realidad
Pasa que a eso nunca lo había analizao'
Sin conocerme tanto les puedo contar que soy

Chico tranquilo, sin nada para opinar
Siempre en lo mío, tal vez soy egoísta
Pocos amigos, pero mucha historia pa' contar
Un reservado, loco, tímido, pero pegao'

Algunos dicen "Sí", otros dicen que no
Y las buenas pa' ti, también las buenas pa' vos
Yo sólo sigo aquí, sentadito en el sillón
Siendo un chico aburrido, perezoso y dormilón

Perezoso y dormilón
(Ah-oh, ah-oh, ah-oh)
Perezoso y dormilón
(Ah-oh, ah-oh, ah-oh...)

Forever alone, no me hablen de amor
Estoy bien con mis gatas, mi flia, mis panas, mi gira, mi roll
Así me siento mejor, má'-má' piquete, más flow
Salgo siempre en luna llena y mis fellas condenados para el millón

Me tiene mal ese ron y ese Fernet de litro
Y la Play 4 y el sushi, los party, las mamis que vienen al show
Pero para despejarme sólo prefiero acostarme
Quedar 'quilito en mi cama, olvidar los celulares

Ese ratito no llamen, en ese momento no llamen
Que no voy a contestarles, no llamen, no llamen
Voy a contarles, contarles, contarles
Que no soy nadie tan interesante

Y por si queda duda cómo soy en serio
Aprovecho el ratito para confesarles que soy

Chico tranquilo, sin nada para opinar
Siempre en lo mío, tal vez soy egoísta
Pocos amigos, pero mucha historia pa' contar
Un reservado, loco, tímido, pero pegao'

Algunos dicen "Sí", otros dicen que no
Y las buenas pa' ti, también las buenas pa' vos
Yo sólo sigo aquí, sentadito en el sillón
Siendo un chico aburrido, perezoso y dormilón

Perezoso y dormilón
(Ah-oh, ah-oh, ah-oh)
Perezoso y dormilón
(Ah-oh, ah-oh, ah-oh...)
Perezoso y dormilón
"""

mi_reproductor.agregar_cancion("Forever Alone", letra_forever_alone)
mi_reproductor.reproducir("Forever Alone")
