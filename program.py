import tabla as t
import random
import sys

def recibir_argumentos():
    """Lee los argumentos de la línea de comandos: el nombre del jugador y,
    opcionalmente, las fichas en línea, las filas y las columnas.

    Parámetros: ninguno (los argumentos se leen de sys.argv).
    Devuelve: una lista [nombre, fichas_en_linea, filas, columnas]. Si solo se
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

    
    return args

def texto_a_numero(texto):
    """Convierte un texto en un número entero.

    Parámetros: texto, la cadena que se quiere convertir.
    Devuelve: el número entero, o -1 si el texto no es un número válido.
    """
    numero = -1
    if texto.isdigit():
        numero = int(texto)
    return numero

def demandar_columna():
    """Pide al jugador por teclado una columna, y repite la pregunta hasta
    que escribe un número entero mayor o igual que 0.

    Parámetros: ninguno.
    Devuelve: el número de columna introducido.
    """
    repetir = True
    while repetir:
        print("¿En cual columna quiere colocar una ficha? : ")
        entrada = texto_a_numero(input())
        if isinstance(entrada,int) and entrada >= 0:
            return entrada
        print("\nla columna no existe\n")
        
def columna_ordenador(tabla):
    """Elige al azar una columna en la que se pueda colocar una ficha.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: el número de la columna elegida.
    """
    #al azar
    columnas_libres = []
    for columna in range(len(tabla[0])):
        if t.columna_valida(tabla,columna):
            columnas_libres.append(columna)
    posicion_aleatoria = random.choice(columnas_libres)

    return posicion_aleatoria
    
def columna_ordenador_plus(tabla,fichas_en_linea):
    """Elige la columna en la que juega la máquina: si puede ganar en alguna
    columna, juega ahí; si no, y el jugador ganaría en alguna, la bloquea;
    si no se da ninguno de los dos casos, elige al azar entre las columnas libres.

    Parámetros:
        tabla, el tablero (lista de listas).
        fichas_en_linea, las fichas en línea necesarias para ganar.
    Devuelve: el número de la columna elegida.
    """
    columnas_libres = []
    for columna in range(len(tabla[0])):
        if t.columna_valida(tabla,columna):
            columnas_libres.append(columna)
    posicion_aleatoria = random.choice(columnas_libres)
    
    # ¿puede ganar la máquina?
    for columna in columnas_libres:
        fila,tabla_temp = t.colocar_ficha_temp(tabla,columna,1)
        if t.comprueba_ganador(tabla_temp,fila,columna,fichas_en_linea):
            return columna

    # ¿tiene que bloquear al jugador?
    for columna in columnas_libres:
        fila,tabla_temp = t.colocar_ficha_temp(tabla,columna,0)
        if t.comprueba_ganador(tabla_temp,fila,columna,fichas_en_linea):
            return columna

    return posicion_aleatoria

def main():
    """Programa principal. Lee los argumentos y, si son correctos, juega la
    partida entre el jugador y la máquina hasta que alguien gana o hay empate.
    Si los argumentos no son correctos, muestra cómo usar el programa.

    Parámetros: ninguno.
    Devuelve: nada.
    """
    args = recibir_argumentos()
    argumentos_incorrectos = False
    for arg in args:
        if arg == -1:
            argumentos_incorrectos = True
    
    nombre, fichas_en_linea, filas, columnas = args[0], args[1], args[2], args[3]
    
    if filas < fichas_en_linea or columnas < fichas_en_linea:
        argumentos_incorrectos = True
    
    if argumentos_incorrectos:
        print("Uno o mas argumentos fueron escritos incorrectamente, los argumentos deben llevar el siguente formato:")
        print("python3 program.py <nombre> [<n> <filas> <columnas>]")
        print("<nombre>     Nombre del jugador (obligatorio)")
        print("<n>          Fichas en raya, mínimo 4 (por defecto, 4)")
        print("<filas>      Filas del tablero, mínimo n (por defecto, 6)")
        print("<columnas>   Columnas del tablero, mínimo n (por defecto, 7)")

    else:

        tabla = t.crear_tabla(filas,columnas)
        
        terminar = False
        while not terminar:
            t.limpiar_pantalla()
            t.imprimir_tabla(tabla)
            pedir_columna = True
            while pedir_columna:
                posicion = demandar_columna()
                if posicion > columnas-1 or t.fila_vacia_mas_alta(tabla,posicion) == -1:
                    print("\nno se puede colocar una ficha en esa columna\n")
                else:
                    pedir_columna = False
            
            
            t.animar_caida(tabla,posicion,0)
            fila = t.colocar_ficha(tabla,posicion,0)
            if t.comprueba_ganador(tabla,fila,posicion,fichas_en_linea):
                t.imprimir_tabla(tabla)
                print("ganaste")
                terminar = True

            t.limpiar_pantalla()
            if not terminar:
                posicion = columna_ordenador_plus(tabla,fichas_en_linea)
                t.animar_caida(tabla,posicion,1)
                fila = t.colocar_ficha(tabla,posicion,1)
            
            if t.comprueba_ganador(tabla,fila,posicion,fichas_en_linea):
                print("perdiste")
                terminar = True
            
            if not t.hay_espacio_vacio_tabla(tabla):
                print("empate")
                terminar = True


if __name__ == "__main__":
    main()