album = {"codigo": '',"titulo": ' ', "Artista": ' ', "genero": ' ',
           "año_lanzamiento": ' ',"sello_discografia": ' ',
           "es_nacional": ''}
catalogo = {"codigo": 0, "precio": 0, "copias": 0}
print (album)
print(catalogo)
def menu():
    print('''
=========== M E N U P R I N C I P A L ============
1. copias por genero.
2. Busqueda de albumes por rango de precio.
3. actualizar precios de album.
4. agregar album.
5. eliminar album.
6. salir.
==================================================
''')

def copias_genero(albumes,catalogo,genero):
    busqueda = input("ingrese el genero musical que busca.")
    if busqueda in album[3]:
        print("genero musical encontrado")
        print(album)


def busqueda_precio(albumes,catalogo,p_min,p_max):
    print("2")


def buscar_codigo(album,codigo):
    print("3")

def agregar_album():
    print("4")

def eliminar_album():
    print(5)

while True:
    menu()
    opc=input("ingrese su opcion.")
    if opc == "1":
        copias_genero()
    elif opc == "2":
        busqueda_precio()
    elif opc ==  "3":
        buscar_codigo()
    elif opc == "4":
        agregar_album()
    elif opc == "5":
        eliminar_album()
    elif opc == "6":
        print("programa finalizado.")
        break
    else:
        print("opcion incorrecta")
