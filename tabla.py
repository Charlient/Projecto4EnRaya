FILAS = 6
COLUMNAS = 7
FICHAS_EN_LINEA = 4

VACIO = "."
FICHA_JUGADOR = "X"
FICHA_MAQUINA = "O"
FUERA_TABLERO = "_"
def crear_tabla(filas = FILAS, columnas = COLUMNAS):
    return [[VACIO] * filas for _ in range (columnas)]

def imprimir_tabla(tabla): #tabla = lista de listas
    print("   ", *range(len(tabla[0])))
    for i, fila in enumerate(tabla):
        print(i,"|",*fila,"|", sep=" ")

def columna_valida(tabla, columna): #tabla = lista de listas, columna = numero de columna empezando desde 0
    if columna > len(tabla[0]) -1 or columna < 0:
        return False
    
    valido = True
    if tabla[0][columna] != VACIO:
        valido = False
    return valido
        
def fila_valida(tabla, fila):
    if fila < 0 or fila > len(tabla)-1:
        return False
    return True

def colocar_ficha(tabla, columna, ficha): #tabla = lista de listas, ficha = 0 jugador, 1 computadora
    fila_a_colocar = fila_vacia_mas_alta(tabla,columna)
    if fila_a_colocar != -1:
        tabla[fila_a_colocar][columna] = FICHA_JUGADOR if ficha == 0 else FICHA_MAQUINA
    return fila_a_colocar

def no_hay_espacio_vacio_tabla(tabla): #tabla = lista de listas
    for columna in range(len(tabla[0])):
        if columna_valida(tabla,columna):
            vacio = True

def gana_horizontalmente(tabla,fila,columna,n = FICHAS_EN_LINEA):
    ficha = tabla[fila][columna]
    if ficha == VACIO:
        return False
    
    total = 1

    des = 1
    izq = True
    der = True

    while izq:
        if columna_valida(tabla,columna-des):
            if tabla[fila][columna-des] == ficha:
                total += 1
                des += 1
            else:
                izq = False
        else:
            izq = False
    des = 1
    while der:   
        if columna_valida(tabla,columna+des):
            if tabla[fila][columna+des] == ficha:
                total += 1
                des +=1
            else:
                der = False
        else:
            der = False 
    
    return total >= n
             
def gana_verticalmente(tabla,fila,columna,n = FICHAS_EN_LINEA):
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

def gana_diagonalmente(tabla,fila,columna,n = FICHAS_EN_LINEA):
    ficha = tabla[fila][columna]
    if ficha == VACIO:
        return False
    
    total = 1

    

    #izquierda
    arr = True
    abj = True
    des = 1
    while arr:
        if columna_valida(tabla,columna-des) and fila_valida(tabla,fila-des):
            if tabla[fila-des][columna-des] == ficha:
                total += 1
                des += 1
            else:
                arr = False
        else:
            arr = False
    
    des = 1
    while abj:
        if columna_valida(tabla,columna-des) and fila_valida(tabla,fila+des):
            if tabla[fila+des][columna-des] == ficha:
                total += 1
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
        if columna_valida(tabla,columna+des) and fila_valida(tabla,fila-des):
            if tabla[fila-des][columna+des] == ficha:
                total += 1
                des += 1
            else:
                arr = False
        else:
            arr = False
    
    des = 1
    while abj:
        if columna_valida(tabla,columna+des) and fila_valida(tabla,fila+des):
            if tabla[fila+des][columna+des] == ficha:
                total += 1
                des += 1
            else:
                abj = False
        else:
            abj = False
    
    return total >= n

def comprueba_ganador(tabla,fila,columna,n = FICHAS_EN_LINEA):
    if gana_horizontalmente(tabla,fila,columna,n) or gana_verticalmente(tabla,fila,columna,n) or gana_diagonalmente(tabla,fila,columna,n):
        return True
    return False

def fila_vacia_mas_alta(tabla, columna): #return -1 si no hay espacios vacios en la columna, cuenta desde arriba hacia abajo para que se pueda usar como indice
    if not columna_valida(tabla,columna):
        return -1
    
    fila_num = -1
    for fila in tabla:
        if fila[columna] == VACIO:
            fila_num += 1
    return fila_num
        
def ultima_ficha_columna(tabla, columna):
    if columna_valida(tabla,columna):
        return FUERA_TABLERO

    if fila_valida(tabla,fila_vacia_mas_alta(tabla,columna)+1):
        return tabla[fila_vacia_mas_alta(tabla,columna)+1][columna]
if __name__ == "__main__":
    pass