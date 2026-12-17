import tabla as t
import random
import sys

def recibir_argumentos():
    cantidad_argumentos = len(sys.argv)-1
    args = [] #["nombre", fichas en linea, filas, columnas]
    if cantidad_argumentos == 1:
        args.append(sys.argv[1])
        args.append(t.FICHAS_EN_LINEA)
        args.append(t.FILAS)
        args.append(t.COLUMNAS)
    elif cantidad_argumentos == 4:
        args.append(sys.argv[1])
        args.append(texto_a_numero(sys.argv[2]))
        args.append(texto_a_numero(sys.argv[3]))
        args.append(texto_a_numero(sys.argv[4]))
    elif cantidad_argumentos == 0:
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
    repetir = True
    while repetir:
        print("¿En cual columna quiere colocar una ficha? : ")
        entrada = texto_a_numero(input())
        if isinstance(entrada,int) and entrada >= 0:
            return entrada
        print("\nla columna no existe")
        
    

def columna_ordenador():
    pass

def main():
    args = recibir_argumentos()
    argumentos_incorrectos = False
    for arg in args:
        if arg == -1:
            argumentos_incorrectos = True
    
    if argumentos_incorrectos:
        print("Uno o mas argumentos fueron escritos incorrectamente, los argumentos deben llevar el siguente formato:")
        print("python3 program.py <nombre> [<n> <filas> <columnas>]")
        print("<nombre>     Nombre del jugador (obligatorio)")
        print("<n>          Fichas en raya, mínimo 4 (por defecto, 4)")
        print("<filas>      Filas del tablero, mínimo n (por defecto, 6)")
        print("<columnas>   Columnas del tablero, mínimo n (por defecto, 7)")

    else:
        tabla = t.crear_tabla(9,5)
        t.colocar_ficha(tabla,0,0)
        t.colocar_ficha(tabla,0,1)
        t.colocar_ficha(tabla,2,0)
        t.colocar_ficha(tabla,1,0)
        t.colocar_ficha(tabla,3,1)
        t.colocar_ficha(tabla,1,0)
        t.colocar_ficha(tabla,1,0)
        t.colocar_ficha(tabla,1,0)
        t.colocar_ficha(tabla,1,0)
        t.colocar_ficha(tabla,2,0)
        t.colocar_ficha(tabla,3,0)
        t.colocar_ficha(tabla,3,0)
        t.colocar_ficha(tabla,4,0)
        t.colocar_ficha(tabla,4,0)
        t.colocar_ficha(tabla,4,0)
        t.colocar_ficha(tabla,4,0)
        t.imprimir_tabla(tabla)
        print(t.columna_valida(tabla,9))
        print(t.columna_valida(tabla,0))
        print(t.flia_vacia_mas_alta(tabla,0))
        print(t.flia_vacia_mas_alta(tabla,1))
        print(t.gana_horizontalmente(tabla,4,0))
        print(t.gana_verticalmente(tabla,4,1))
        print(t.gana_diagonalmente(tabla,4,1))

if __name__ == "__main__":
    main()