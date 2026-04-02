import random

from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input("¡Bienvenido al juego! Por favor, ingresa tu nombre: ") # Pido el nombre del jugador para crear su personaje, el resto de atributos los asigno yo
    jugador = Jugador(nombre_jugador) # Solo le doy nombre porque el resto de atributos los asigno yo

    enemigos = [
        Enemigo("Alien", 50, 10), # Le doy nombre, salud y daño a cada enemigo porque esta requerido para su creación
        Enemigo("Robot", 30, 5),
        Enemigo("Monstruo", 70, 15),
    ]

    enemigos_derrotados = [] # Creo una lista vacia para guardar los enemigos derrotados, esto es un "Setter" porque le estoy dando un nuevo atributo a la lista de enemigos derrotados

    print("¡Comienza la aventura!")

    while enemigos: # Hacemos que siempre entre
        enemigo_actual = random.choice(enemigos) # Elijo un enemigo aleatorio de la lista de enemigos
        if enemigo_actual in enemigos_derrotados: # Si el enemigo ya fue derrotado, se vuelve a elegir otro
            continue    
        print(f"Te encontraste con un {enemigo_actual.nombre} en el camino.")

        while enemigo_actual.salud > 0:
            accion = input("¿Qué quieres hacer? (atacar/huir): ").lower() # Le pregunto al jugador que quiere hacer, y pongo la respuesta en minuscula 
            
            if accion == "atacar":
                dano_jugador = jugador.atacar() # El jugador ataca y se guarda el daño que hizo, esto es un "Setter" porque le estoy dando un nuevo atributo al enemigo
                print(f"¡Atacaste al {enemigo_actual.nombre} y le hiciste {dano_jugador} de daño!")
                enemigo_actual.recibir_dano(dano_jugador) # El enemigo recibe el daño del jugador (obligatorio), esto es un "Getter" porque le estoy pidiendo un atributo al enemigo
                
                if enemigo_actual.salud <= 0:
                    dano_enemigo = enemigo_actual.atacar() # El enemigo ataca y se guarda el daño que hizo, esto es un "Setter" porque le estoy dando un nuevo atributo al jugador
                    print(f"¡El {enemigo_actual.nombre} te atacó y te hizo {dano_enemigo} de daño!")
                    jugador.recibir_dano(dano_enemigo) # El jugador recibe el daño del enemigo (obligatorio), esto es un "Getter" porque le estoy pidiendo un atributo al jugador

            elif accion == "huir":
                print("¡Huiste del combate!")
                break # Si el jugador huye, se sale del combate y se vuelve a elegir un enemigo aleatorio
        
        if jugador.salud <= 0: # Si la salud del jugador es menor o igual a 0, se termina el juego
            print("¡Has perdido la partida!")
            break # Salgo del juego

        if enemigo_actual.salud <= 0: 
            enemigos_derrotados.append(enemigo_actual) # Si el enemigo fue derrotado, se agrega a la lista de enemigos derrotados
            enemigos.remove(enemigo_actual) # Se elimina el enemigo derrotado de la lista de enemigos para que no vuelva a aparecer

        jugador.ganar_experiencia(20) # El jugador gana experiencia por cada enemigo derrotado, esto es un "Setter" porque le estoy dando un nuevo atributo al jugador

        continuar = input("¿Quieres continuar jugando? (s/n): ").lower() # Le pregunto al jugador 
        
        if continuar != "s": # Si el jugador no quiere continuar, se termina el juego
            print("¡Gracias por haber jugado!")
            break # Salgo del juego

    if not enemigos: # Si no quedan enemigos, el jugador gana la partida
        print("¡Felicidades! Has derrotado a todos los enemigos y ganado la partida!")

if __name__ == "__main__": # Nos asegura que solo podremos ejecutar el juego si estamos en el archivo main.py, y no si importamos este archivo desde otro lado
    main()