juegos = {
 'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
'NovaStudio'],
 'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
'BrightWorks'],
 'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,
'OrionGames'],
 'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
'VelocityLab'],
 'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
'GreenSeed'],
 'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
'IronGate'],
}

inventario = {
 'G001': [9990, 7],
 'G002': [19990, 0],
 'G003': [42990, 3],
 'G004': [14990, 5],
 'G005': [17990, 9],
 'G006': [39990, 2],
}



def stock_plataforma(plataforma):
    total=0

    for clave, datos in plataforma:
        print(f"")

def eliminar_juego(codigo):
    for codigo in juegos:
        print(".-",codigo)
    eli=input("que juego deseas eleminar?: ")
    if eli:
        print("codigo", eli ,"inexistente")
        return False
    elif eli:
        del juegos[eli]
        del inventario[eli]
        print("se ha eliminado el juego de forma exitosa")
        return True

def actualizar_precio(codigo, nuevo_precio):
    codigo=codigo.strup().upper()
    if codigo in inventario:
        inventario[codigo][0]=nuevo_precio
        return True
    else:
        return False
        
def valicio(dic):
    if dic>=0:
        return True
    else:
        return False

def mostrar(dic):
    for din, datos in dic.items():
        print(f"{din}.- {datos}")
        print(f"precio: {inventario[din][0]}")
        print(f"stock: {inventario[din]}")

def agregar_juego(dic, inte):
    codigo=input("ingresar el codigo del juego: ")
    titulo=input("ingresar el tutulo: ")
    plataforma=input("ingresar plataforma: ")
    genero=input("ingresar genero del juego: ")
    clasificacion=input("ingresar calificacion del juego: ")
    multiplayer=input("es multiplayer? (S/N): ")
    editor=input("ingresar editor: ")
    precio=inte(input("ingresar precio: "))
    # busqueda_precio(precio)
    stock=int(input("cuanto hay en stock?: "))
    # valicio(stock)
    dic[codigo]=[titulo, plataforma, genero, clasificacion, multiplayer, editor]
    inte[codigo]=[precio, stock]
    print("juego agregado")

def busqueda_precio(min_pre, max_pre):
    min_pre=int(input("ingrese precio minimo: "))
    max_pre=int(input("ingrese precio maximo: "))

def menu():
    while True:
        print("="*20, "MENU", "="*20)
        print("1.-Stock por plataforma")
        print("2.-Búsqueda de juegos por rango de precio")
        print("3.-Actualizar precio de juego")
        print("4.-Agregar juego")
        print("5.-Eliminar juego")
        print("6.- Salir")
        print("="*44)
        op=int(input("que opcion desea hacer?: "))
        match op:
            case 1:
                plataforma=input("que plataforma desea ver?")
                stock_plataforma(plataforma)
            case 2:
                busqueda_precio(inventario)
            case 3:
                mostrar(juegos)
                codig=input("cual precio desea actualizar")
                actualizar_precio(codig)
            case 4:
                agregar_juego(juegos, inventario)
            case 5:
                eliminar_juego(juegos)
            case 6:
                print("PROGAMA TERMINADO")
                break
            case _:
                print("opcion inexsitente")

menu()