

import random


class Enemigo:
    def __init__(self, nombre, salud, dano):
        self.nombre = nombre
        self.salud = salud
        self.dano = dano

    def atacar(self):
        return random.randint(5,15)
    
    def recibir_dano(self, dano):
        self.salud -= dano # Resto el daño a la salud del enemigo
        if self.salud <= 0:
            print(f"¡Has derrotado a {self.nombre}!")
            return True # Devuelve True si el enemigo ha sido derrotado
        return False # Devuelve False si el enemigo aún no ha sido derrotado