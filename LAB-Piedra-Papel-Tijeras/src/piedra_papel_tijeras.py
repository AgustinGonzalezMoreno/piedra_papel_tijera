import random

opciones = ["piedra", "papel", "tijeras"]


def ordenador_decide_jugada():
    '''
    Elegir aleatoriamente piedra, papel o tijera
    '''
    i = random.randint(0, 2)
    return opciones[i]
    

def usuario_decide_jugada():
    ''' 
    Pide al usuario que elija entre piedra, papel o tijeras y devuelve la elección.     
    '''
    eleccion_usuario = input("Elige piedra, papel o tijeras: ")
    while (not(eleccion_usuario in opciones)):
        eleccion_usuario = input("Elige piedra, papel o tijeras: ")
    return eleccion_usuario


def determina_ganador(jugada_usuario, jugada_ordenador):
    if not (jugada_usuario in opciones) and (jugada_ordenador in opciones):
        raise ValueError
    if jugada_usuario == jugada_ordenador:
        return "Empate"
    elif jugada_usuario == "piedra" and jugada_ordenador == "tijeras":
        return "Ganaste"
    elif jugada_usuario == "tijera" and jugada_ordenador == "papel":
        return "Ganaste"
    elif  jugada_usuario == "papel" and jugada_ordenador == "piedra":
        return "Ganaste"
    else:
        return "Perdiste"
    


def jugar():
    print("bienvenido a PPT")
    pc = ordenador_decide_jugada()
    jugador = usuario_decide_jugada()
    resultado = determina_ganador(jugada_usuario=jugador, jugada_ordenador=pc)
    print("El pc ha elegido: "+pc)
    print(resultado)

def jugar_torneo(rondas:int):
    print("bienvenido vamos a jugar rondas")
    jugadas = 0
    puntos_pc=0
    puntos_jugador=0
    while (jugadas<rondas):
        pc = ordenador_decide_jugada()
        jugador = usuario_decide_jugada()
        resultado = determina_ganador(jugada_usuario=jugador, jugada_ordenador=pc)
        if resultado == "Ganaste":
            puntos_jugador+=1
            jugadas+=1
        elif resultado == "Perdiste":
            puntos_pc+=1
            jugadas+=1

        print("En esta ronda"+ resultado)

    print(f"ganaste {puntos_jugador} veces y perdiste {puntos_pc}")
    if(puntos_jugador>puntos_pc):
        print("perdiste la partida")
    else:
        print("perdiste la partida")



if __name__ == '__main__':
    jugar_torneo(3)