import tauler as t
import random
import sys

MINIMO_FICHAS_EN_LINEA = 4
FACIL = 1
DIFICIL = 2

def llegeix_arguments():
    """Lee los argumentos de la línea de comandos: el nombre del jugador y,
    opcionalmente, las fichas en línea, las filas y las columnas.

    Parámetros: ninguno (los argumentos se leen de sys.argv).
    Devuelve: una tupla (nombre, fichas_en_linea, filas, columnas). Si solo se
    da el nombre, se usan los valores por defecto. Un número no válido se
    devuelve como -1, y si la cantidad de argumentos no es 1 ni 4, todos los
    valores son -1.
    """
    cantidad_argumentos = len(sys.argv)-1
    args = [] #["nombre", fichas en linea, filas, columnas]
    if cantidad_argumentos == 1:
        args.append(sys.argv[1])
        args.append(t.FICHAS_EN_LINEA)
        args.append(t.FILAS)
        args.append(t.COLUMNAS)
    elif cantidad_argumentos == 4:
        args.append(sys.argv[1])
        for i in range(2,5):
            args.append(texto_a_numero(sys.argv[i]))

    else:
        for _ in range(4):
            args.append(-1)


    return tuple(args)

def texto_a_numero(texto):
    """Convierte un texto en un número entero.

    Parámetros: texto, la cadena que se quiere convertir.
    Devuelve: el número entero, o -1 si el texto no es un número válido.
    """
    numero = -1
    if texto.isdigit():
        numero = int(texto)
    return numero

def demana_columna(tabla):
    """Pide al jugador por teclado una columna, y repite la pregunta hasta
    que escribe una válida: un número de columna del tablero que no esté llena.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: el número de la columna elegida.
    """
    ultima_columna = len(tabla[0]) - 1
    columna = -1
    pedir_columna = True
    while pedir_columna:
        print(f"¿En qué columna quieres colocar tu ficha? (0-{ultima_columna}): ")
        columna = texto_a_numero(input())
        if t.columna_valida(tabla,columna):
            pedir_columna = False
        elif t.columna_existe(tabla,columna):
            print(f"\nLa columna {columna} está llena, elige otra.\n")
        else:
            print(f"\nEscribe un número de columna entre 0 y {ultima_columna}.\n")
    return columna

def demandar_dificultad():
    """Pide al jugador por teclado la dificultad de la partida, y repite la
    pregunta hasta que escribe una opción válida.

    Parámetros: ninguno.
    Devuelve: FACIL (el ordenador juega al azar) o DIFICIL (el ordenador
    intenta ganar y bloquear al jugador).
    """
    dificultad = -1
    pedir_dificultad = True
    while pedir_dificultad:
        print(f"Elige la dificultad: {FACIL} = fácil, {DIFICIL} = difícil")
        dificultad = texto_a_numero(input())
        if dificultad == FACIL or dificultad == DIFICIL:
            pedir_dificultad = False
        else:
            print(f"\nEscribe {FACIL} o {DIFICIL}.\n")
    return dificultad

def columna_ordinador(tabla):
    """Elige al azar una columna en la que se pueda colocar una ficha.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: el número de la columna elegida, o -1 si no queda ninguna columna libre.
    """
    #al azar
    columnas_libres = []
    for columna in range(len(tabla[0])):
        if t.columna_valida(tabla,columna):
            columnas_libres.append(columna)
    if len(columnas_libres) == 0:
        return -1
    posicion_aleatoria = random.choice(columnas_libres)

    return posicion_aleatoria
    
def columna_ordenador_plus(tabla,fichas_en_linea):
    """Elige la columna en la que juega la máquina: si puede ganar en alguna
    columna, juega ahí; si no, y el jugador ganaría en alguna, la bloquea;
    si no se da ninguno de los dos casos, elige al azar entre las columnas libres.

    Parámetros:
        tabla, el tablero (lista de listas).
        fichas_en_linea, las fichas en línea necesarias para ganar.
    Devuelve: el número de la columna elegida, o -1 si no queda ninguna columna libre.
    """
    columnas_libres = []
    for columna in range(len(tabla[0])):
        if t.columna_valida(tabla,columna):
            columnas_libres.append(columna)
    if len(columnas_libres) == 0:
        return -1
    posicion_aleatoria = random.choice(columnas_libres)
    
    # ¿puede ganar la máquina?
    for columna in columnas_libres:
        fila,tabla_temp = t.colocar_ficha_temp(tabla,columna,1)
        if t.comprova_guanyador(tabla_temp,fila,columna,fichas_en_linea):
            return columna

    # ¿tiene que bloquear al jugador?
    for columna in columnas_libres:
        fila,tabla_temp = t.colocar_ficha_temp(tabla,columna,0)
        if t.comprova_guanyador(tabla_temp,fila,columna,fichas_en_linea):
            return columna

    return posicion_aleatoria

def main():
    """Programa principal. Lee los argumentos y, si son correctos, pide la
    dificultad y juega la partida entre el jugador y el ordenador hasta que
    alguien gana o hay empate. Si los argumentos no son correctos, muestra
    cómo usar el programa.

    Parámetros: ninguno.
    Devuelve: nada.
    """
    args = llegeix_arguments()
    argumentos_incorrectos = False
    for arg in args:
        if arg == -1:
            argumentos_incorrectos = True

    nombre, fichas_en_linea, filas, columnas = args

    if fichas_en_linea < MINIMO_FICHAS_EN_LINEA or filas < fichas_en_linea or columnas < fichas_en_linea:
        argumentos_incorrectos = True
    
    if argumentos_incorrectos:
        print("Uno o mas argumentos fueron escritos incorrectamente, los argumentos deben llevar el siguente formato:")
        print("python3 quatre.py <nombre> [<n> <filas> <columnas>]")
        print("<nombre>     Nombre del jugador (obligatorio)")
        print("<n>          Fichas en raya, mínimo 4 (por defecto, 4)")
        print("<filas>      Filas del tablero, mínimo n (por defecto, 6)")
        print("<columnas>   Columnas del tablero, mínimo n (por defecto, 7)")

    else:
        dificultad = demandar_dificultad()

        tabla = t.crea_tauler(filas,columnas)
        t.limpiar_pantalla()
        t.imprimeix_tauler(tabla)

        turno = 0       # 0 = jugador, 1 = ordenador
        ganador = -1    # -1 = nadie (empate), 0 = jugador, 1 = ordenador
        terminar = False
        while not terminar:
            # obtener la columna, del jugador o del ordenador según el turno
            if turno == 0:
                print(f"Turno de {nombre}.")
                posicion = demana_columna(tabla)
            elif dificultad == DIFICIL:
                posicion = columna_ordenador_plus(tabla,fichas_en_linea)
            else:
                posicion = columna_ordinador(tabla)

            # colocar la ficha y mostrar el tablero
            t.animar_caida(tabla,posicion,turno)
            fila = t.coloca_fitxa(tabla,posicion,turno)
            t.limpiar_pantalla()
            t.imprimeix_tauler(tabla)
            if turno == 1:
                print(f"El ordenador ha elegido la columna {posicion}.")

            # comprobar si hay ganador; si no, si queda espacio; si sigue, cambiar de turno
            if t.comprova_guanyador(tabla,fila,posicion,fichas_en_linea):
                ganador = turno
                terminar = True
            elif not t.hi_ha_espai(tabla):
                terminar = True
            else:
                turno = 1 - turno   # pasa de 0 a 1 y de 1 a 0

        if ganador == 0:
            print(f"¡Has ganado, {nombre}!")
        elif ganador == 1:
            print(f"Ha ganado el ordenador. ¡Otra vez será, {nombre}!")
        else:
            print("Empate: el tablero está lleno y nadie ha hecho línea.")


if __name__ == "__main__":
    main()