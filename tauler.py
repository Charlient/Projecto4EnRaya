import time
import os

FILAS = 6
COLUMNAS = 7
FICHAS_EN_LINEA = 4

VACIO = "."
FICHA_JUGADOR = "X"
FICHA_MAQUINA = "O"
FUERA_TABLERO = "_"

def crea_tauler(filas = FILAS, columnas = COLUMNAS):
    """Crea un tablero vacío.

    Parámetros:
        filas, el número de filas (por defecto, FILAS).
        columnas, el número de columnas (por defecto, COLUMNAS).
    Devuelve: una lista de listas, una por fila, con todas las casillas a VACIO.
    """
    return [[VACIO] * columnas for _ in range (filas)]

def imprimeix_tauler(tabla): #tabla = lista de listas
    """Muestra el tablero por pantalla, con el número de cada columna encima.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: nada. Si el tablero no tiene filas, no muestra nada.
    """
    if len(tabla) == 0:
        return
    print(" ", *range(len(tabla[0])))
    for fila in tabla:
        print("|", *fila, "|")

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

def coloca_fitxa(tabla, columna, ficha): #tabla = lista de listas, ficha = 0 jugador, 1 computadora
    """Coloca una ficha en la casilla vacía más baja de una columna.
    Modifica el tablero que recibe.

    Parámetros:
        tabla, el tablero (lista de listas).
        columna, el número de la columna (empezando en 0).
        ficha, 0 para una ficha del jugador o 1 para una de la máquina.
    Devuelve: la fila donde se colocó la ficha, o -1 si la columna no existe,
    si está llena o si ficha no es 0 ni 1 (en esos casos no se coloca nada).
    """
    fila_a_colocar = fila_vacia_mas_alta(tabla,columna)
    if ficha != 0 and ficha != 1:
        fila_a_colocar = -1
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
    (-1 si la columna no existe, si está llena o si ficha no es 0 ni 1) y la
    copia del tablero con la ficha (sin cambios si no se pudo colocar).
    """
    fila_a_colocar = fila_vacia_mas_alta(tabla,columna)
    if ficha != 0 and ficha != 1:
        fila_a_colocar = -1
    tabla_temp = []
    for fila in tabla:
        tabla_temp.append(fila[:])

    if fila_a_colocar != -1:
        tabla_temp[fila_a_colocar][columna] = FICHA_JUGADOR if ficha == 0 else FICHA_MAQUINA
    return fila_a_colocar,tabla_temp

def hi_ha_espai(tabla): #tabla = lista de listas
    """Comprueba si queda alguna columna en la que se pueda colocar una ficha.

    Parámetros: tabla, el tablero (lista de listas).
    Devuelve: True si hay al menos una columna con espacio, False si el tablero está lleno.
    """
    vacio = False
    for columna in range(len(tabla[0])):
        if columna_valida(tabla,columna):
            vacio = True
    return vacio

def guanya_horitzontal(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea horizontal de
    al menos n fichas iguales.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si hay línea, False si no la hay, si la casilla está vacía
    o si está fuera del tablero.
    """
    if not fila_valida(tabla,fila) or not columna_existe(tabla,columna):
        return False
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
             
def guanya_vertical(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea vertical de
    al menos n fichas iguales.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si hay línea, False si no la hay, si la casilla está vacía
    o si está fuera del tablero.
    """
    if not fila_valida(tabla,fila) or not columna_existe(tabla,columna):
        return False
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
    Devuelve: nada. Si la columna no existe, si está llena o si ficha no es
    0 ni 1, no muestra nada.
    """
    fila_final = fila_vacia_mas_alta(tabla, columna)
    if ficha != 0 and ficha != 1:
        fila_final = -1
    for fila in range(fila_final + 1):
        tabla_temp = [f[:] for f in tabla]
        tabla_temp[fila][columna] = FICHA_JUGADOR if ficha == 0 else FICHA_MAQUINA
        limpiar_pantalla()
        imprimeix_tauler(tabla_temp)
        time.sleep(0.2)

def limpiar_pantalla():
    """Borra la pantalla de la terminal (con cls en Windows y clear en el resto).

    Parámetros: ninguno.
    Devuelve: nada.
    """
    os.system("cls" if os.name == "nt" else "clear")

def guanya_diagonal(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea diagonal de al
    menos n fichas iguales, en cualquiera de las dos diagonales.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si hay línea en alguna diagonal, False si no la hay, si la
    casilla está vacía o si está fuera del tablero.
    """
    if not fila_valida(tabla,fila) or not columna_existe(tabla,columna):
        return False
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

def comprova_guanyador(tabla,fila,columna,n = FICHAS_EN_LINEA):
    """Comprueba si la ficha de una casilla forma una línea de al menos n
    fichas iguales en horizontal, en vertical o en diagonal.

    Parámetros:
        tabla, el tablero (lista de listas).
        fila, la fila de la ficha que se comprueba.
        columna, la columna de la ficha que se comprueba.
        n, las fichas en línea necesarias para ganar (por defecto, FICHAS_EN_LINEA).
    Devuelve: True si esa ficha da la victoria, False si no.
    """
    if guanya_horitzontal(tabla,fila,columna,n) or guanya_vertical(tabla,fila,columna,n) or guanya_diagonal(tabla,fila,columna,n):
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
        columna, el número de la columna (empezando en 0).
    Devuelve: FUERA_TABLERO si la columna no existe o si todavía se puede
    colocar una ficha en ella; si la columna está llena, la ficha de su casilla de arriba.
    """
    if not columna_existe(tabla,columna):
        return FUERA_TABLERO
    if columna_valida(tabla,columna):
        return FUERA_TABLERO

    if fila_valida(tabla,fila_vacia_mas_alta(tabla,columna)+1):
        return tabla[fila_vacia_mas_alta(tabla,columna)+1][columna]

if __name__ == "__main__":
    # Pruebas de las funciones del tablero. Solo se ejecutan al lanzar este
    # archivo directamente (python3 tauler.py), no cuando se importa.

    # crea_tauler y hi_ha_espai
    tabla = crea_tauler(6, 7)
    assert len(tabla) == 6 and len(tabla[0]) == 7
    assert hi_ha_espai(tabla)

    # columna_valida y columna_existe
    assert columna_valida(tabla, 0) and columna_valida(tabla, 6)
    assert not columna_valida(tabla, -1) and not columna_valida(tabla, 7)
    assert columna_existe(tabla, 6) and not columna_existe(tabla, 7)

    # coloca_fitxa: las fichas se apilan desde abajo
    assert coloca_fitxa(tabla, 3, 0) == 5
    assert coloca_fitxa(tabla, 3, 1) == 4
    assert tabla[5][3] == FICHA_JUGADOR and tabla[4][3] == FICHA_MAQUINA
    assert fila_vacia_mas_alta(tabla, 3) == 3

    # una columna llena ya no es válida y no se puede colocar en ella
    for _ in range(4):
        coloca_fitxa(tabla, 3, 0)
    assert not columna_valida(tabla, 3)
    assert fila_vacia_mas_alta(tabla, 3) == -1
    assert coloca_fitxa(tabla, 3, 0) == -1

    # colocar_ficha_temp no cambia el tablero original
    fila, copia = colocar_ficha_temp(tabla, 0, 1)
    assert copia[fila][0] == FICHA_MAQUINA and tabla[fila][0] == VACIO

    # tablero lleno
    lleno = crea_tauler(4, 4)
    for columna in range(4):
        for _ in range(4):
            coloca_fitxa(lleno, columna, columna % 2)
    assert not hi_ha_espai(lleno)

    # horizontal, tocando el borde izquierdo
    tabla = crea_tauler()
    for columna in range(4):
        fila = coloca_fitxa(tabla, columna, 0)
    assert guanya_horitzontal(tabla, fila, 3) and guanya_horitzontal(tabla, fila, 0)
    assert not guanya_horitzontal(tabla, fila, 3, 5)

    # vertical, tocando el borde derecho
    tabla = crea_tauler()
    for _ in range(4):
        fila = coloca_fitxa(tabla, 6, 1)
    assert guanya_vertical(tabla, fila, 6)
    assert not guanya_horitzontal(tabla, fila, 6)

    # diagonal que sube hacia la derecha: X en (5,0), (4,1), (3,2), (2,3)
    tabla = crea_tauler()
    for columna in range(4):
        for _ in range(columna):
            coloca_fitxa(tabla, columna, 1)    # fichas O de relleno debajo
        fila = coloca_fitxa(tabla, columna, 0)
    assert guanya_diagonal(tabla, 2, 3) and guanya_diagonal(tabla, 4, 1)

    # diagonal que baja hacia la derecha: X en (2,3), (3,4), (4,5), (5,6)
    tabla = crea_tauler()
    for columna in range(3, 7):
        for _ in range(6 - columna):
            coloca_fitxa(tabla, columna, 1)    # fichas O de relleno debajo
        coloca_fitxa(tabla, columna, 0)
    assert guanya_diagonal(tabla, 2, 3) and guanya_diagonal(tabla, 5, 6)

    # tres fichas en una diagonal y dos en la otra (forma de X) no es victoria
    tabla = [list("......."),
             list("......."),
             list("...XX.."),
             list(".O.OX.."),
             list(".OOXO.."),
             list("XXXOO..")]
    assert not comprova_guanyador(tabla, 4, 2)

    # casillas vacías o fuera del tablero nunca dan victoria
    assert not comprova_guanyador(crea_tauler(), 5, 0)
    assert not comprova_guanyador(tabla, -1, 0) and not comprova_guanyador(tabla, 0, 99)

    imprimeix_tauler(tabla)
    print("Todas las pruebas han pasado.")