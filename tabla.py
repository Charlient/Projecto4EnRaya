import time
import os

FILAS = 6
COLUMNAS = 7
FICHAS_EN_LINEA = 4

VACIO = "."
FICHA_JUGADOR = "X"
FICHA_MAQUINA = "O"
FUERA_TABLERO = "_"

def crear_tabla(filas = FILAS, columnas = COLUMNAS):
    """Crea un tablero vacío.

    Parámetros:
        filas, el número de filas (por defecto, FILAS).
        columnas, el número de columnas (por defecto, COLUMNAS).
    Devuelve: una lista de listas, una por fila, con todas las casillas a VACIO.
    """
    return [[VACIO] * columnas for _ in range (filas)]

def imprimir_tabla(tabla): #tabla = lista de listas
    """Muestra el tablero por pantalla, con el número de cada columna arriba
    y el de cada fila a la izquierda.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: nada.
    """
    print("   ", *range(len(tabla[0])))
    for i, fila in enumerate(tabla):
        print(i,"|",*fila,"|", sep=" ")

def columna_valida(tabla, columna): #tabla = lista de listas, columna = numero de columna empezando desde 0
    """Comprueba si se puede colocar una ficha en una columna, es decir,
    si la columna existe y no está llena.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
    Devuelve: True si la columna existe y su casilla de arriba está vacía, False si no.
    """
    if columna > len(tabla[0]) -1 or columna < 0:
        return False
    
    valido = True
    if tabla[0][columna] != VACIO:
        valido = False
    return valido

def columna_existe(tabla,columna):
    """Comprueba si un número de columna está dentro del tablero.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
    Devuelve: True si la columna está dentro del tablero, False si no.
    """
    if columna > len(tabla[0]) -1 or columna < 0:
        return False
    return True
   
def fila_valida(tabla, fila):
    """Comprueba si un número de fila está dentro del tablero.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, el número de la fila (empezando en 0, la de arriba).
    Devuelve: True si la fila está dentro del tablero, False si no.
    """
    if fila < 0 or fila > len(tabla)-1:
        return False
    return True

def colocar_ficha(tabla, columna, ficha): #tabla = lista de listas, ficha = 0 jugador, 1 computadora
    """Coloca una ficha en la casilla vacía más baja de una columna.
    Modifica el tablero que recibe.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
        ficha, 0 para una ficha del jugador o 1 para una de la máquina.
    Devuelve: la fila donde se colocó la ficha, o -1 si la columna no existe
    o está llena (en ese caso no se coloca nada).
    """
    fila_a_colocar = fila_vacia_mas_alta(tabla,columna)
    if fila_a_colocar != -1:
        tabla[fila_a_colocar][columna] = FICHA_JUGADOR if ficha == 0 else FICHA_MAQUINA
    return fila_a_colocar

def colocar_ficha_temp(tabla, columna, ficha): #tabla = lista de listas, ficha = 0 jugador, 1 computadora, no cambia la lista original
    """Coloca una ficha en la casilla vacía más baja de una columna, pero
    sobre una copia del tablero. El tablero original no cambia.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
        ficha, 0 para una ficha del jugador o 1 para una de la máquina.
    Devuelve: una tupla (fila, tabla_temp): la fila donde se colocó la ficha
    (-1 si la columna no existe o está llena) y la copia del tablero con la ficha.
    """
    fila_a_colocar = fila_vacia_mas_alta(tabla,columna)
    tabla_temp = []
    for fila in tabla:
        tabla_temp.append(fila[:])

    if fila_a_colocar != -1:
        tabla_temp[fila_a_colocar][columna] = FICHA_JUGADOR if ficha == 0 else FICHA_MAQUINA
    return fila_a_colocar,tabla_temp

def hay_espacio_vacio_tabla(tabla): #tabla = lista de listas
    """Comprueba si queda alguna columna en la que se pueda colocar una ficha.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: True si hay al menos una columna con espacio, False si el tablero está lleno.
    """
    vacio = False
    for columna in range(len(tabla[0])):
        if columna_valida(tabla,columna):
            vacio = True
    return vacio

def gana_horizontalmente(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea horizontal de
    al menos n fichas iguales.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si hay línea, False si no la hay o si la casilla está vacía.
    """
    ficha = tabla[fila][columna]
    if ficha == VACIO:
        return False
    
    total = 1

    des = 1
    izq = True
    der = True

    while izq:
        if columna_existe(tabla,columna-des):
            if tabla[fila][columna-des] == ficha:
                total += 1
                des += 1
            else:
                izq = False
        else:
            izq = False
    des = 1
    while der:   
        if columna_existe(tabla,columna+des):
            if tabla[fila][columna+des] == ficha:
                total += 1
                des +=1
            else:
                der = False
        else:
            der = False 
    
    return total >= n
             
def gana_verticalmente(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea vertical de
    al menos n fichas iguales.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si hay línea, False si no la hay o si la casilla está vacía.
    """
    ficha = tabla[fila][columna]
    if ficha == VACIO:
        return False
    
    total = 1

    des = 1
    arr = True
    abj = True

    while arr:
        if fila_valida(tabla,fila-des):
            if tabla[fila-des][columna] == ficha:
                total += 1
                des += 1
            else:
                arr = False
        else:
            arr = False
    des = 1
    while abj:   
        if fila_valida(tabla,fila+des):
            if tabla[fila+des][columna] == ficha:
                total += 1
                des +=1
            else:
                abj = False
        else:
            abj = False 
    
    return total >= n

def animar_caida(tabla, columna, ficha):
    """Muestra una animación de una ficha cayendo por una columna hasta la
    casilla vacía más baja. No modifica el tablero.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
        ficha, 0 para una ficha del jugador o 1 para una de la máquina.
    Devuelve: nada. Si la columna no existe o está llena, no muestra nada.
    """
    fila_final = fila_vacia_mas_alta(tabla, columna)
    for fila in range(fila_final + 1):
        tabla_temp = [f[:] for f in tabla]
        tabla_temp[fila][columna] = FICHA_JUGADOR if ficha == 0 else FICHA_MAQUINA
        limpiar_pantalla()
        imprimir_tabla(tabla_temp)
        time.sleep(0.2)

def limpiar_pantalla():
    """Borra la pantalla de la terminal (con cls en Windows y clear en el resto).

    Parámetros: ninguno.
    Devuelve: nada.
    """
    os.system("cls" if os.name == "nt" else "clear")

def gana_diagonalmente(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea diagonal de al
    menos n fichas iguales, en cualquiera de las dos diagonales.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si hay línea en alguna diagonal, False si no la hay o si la casilla está vacía.
    """
    ficha = tabla[fila][columna]
    if ficha == VACIO:
        return False
    
    total_1 = 1
    total_2 = 1
    #izquierda
    arr = True
    abj = True
    des = 1
    while arr:
        if columna_existe(tabla,columna-des) and fila_valida(tabla,fila-des):
            if tabla[fila-des][columna-des] == ficha:
                total_1 += 1
                des += 1
            else:
                arr = False
        else:
            arr = False
    
    des = 1
    while abj:
        if columna_existe(tabla,columna-des) and fila_valida(tabla,fila+des):
            if tabla[fila+des][columna-des] == ficha:
                total_2 += 1
                des += 1
            else:
                abj = False
        else:
            abj = False

    #derecha
    arr = True
    abj = True
    des = 1
    while arr:
        if columna_existe(tabla,columna+des) and fila_valida(tabla,fila-des):
            if tabla[fila-des][columna+des] == ficha:
                total_2 += 1
                des += 1
            else:
                arr = False
        else:
            arr = False
    
    des = 1
    while abj:
        if columna_existe(tabla,columna+des) and fila_valida(tabla,fila+des):
            if tabla[fila+des][columna+des] == ficha:
                total_1 += 1
                des += 1
            else:
                abj = False
        else:
            abj = False
    
    return total_1 >= n or total_2 >= n

def comprueba_ganador(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea de al menos n
    fichas iguales en horizontal, en vertical o en diagonal.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si esa ficha da la victoria, False si no.
    """
    if gana_horizontalmente(tabla,fila,columna,n) or gana_verticalmente(tabla,fila,columna,n) or gana_diagonalmente(tabla,fila,columna,n):
        return True
    return False

def fila_vacia_mas_alta(tabla, columna): #return -1 si no hay espacios vacios en la columna, cuenta desde arriba hacia abajo para que se pueda usar como indice
    """Busca la casilla vacía más baja de una columna, que es donde caería
    la siguiente ficha.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
    Devuelve: el número de esa fila (contando desde 0, la de arriba), o -1 si
    la columna no existe o está llena.
    """
    if not columna_valida(tabla,columna):
        return -1
    
    fila_num = -1
    for fila in tabla:
        if fila[columna] == VACIO:
            fila_num += 1
    return fila_num
        
def ultima_ficha_columna(tabla, columna):
    """Consulta la ficha de arriba del todo de una columna.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de una columna que exista (empezando en 0).
    Devuelve: FUERA_TABLERO si en la columna todavía se puede colocar una
    ficha; si la columna está llena, la ficha de su casilla de arriba.
    """
    if columna_valida(tabla,columna):
        return FUERA_TABLERO

    if fila_valida(tabla,fila_vacia_mas_alta(tabla,columna)+1):
        return tabla[fila_vacia_mas_alta(tabla,columna)+1][columna]
if __name__ == "__main__":
    pass