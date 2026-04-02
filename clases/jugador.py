

import random


class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.salud = 100 # No hace falta que me la den, la asigno yo
        self.nivel = 1
        self.experiencia = 0

    def atacar(self):
        return random.randint(10, 20) * self.nivel # Da un número aleatorio entre 10 y 20 multiplicado por el nivel del jugador
    
    def recibir_dano(self, dano):
        self.salud -= dano # Resto el daño a la salud del jugador
        if self.salud <= 0:
            print(f"{self.nombre} ha muerto")

    def ganar_experiencia(self, experiencia):
        self.experiencia += experiencia # Sumo la experiencia ganada a la experiencia actual del jugador
        if self.experiencia >= 100:
            self.nivel += 1 # Si la experiencia es mayor o igual a 100, subo de nivel
            self.experiencia = 0 # Reseteo la experiencia a 0 después de subir de nivel
            print(f"{self.nombre} ha subido al nivel {self.nivel}")