
albumes = {
'AL001': ['Tierra y mar', 'Los porteños','rock',2018,'SonidoSur',True],
'AL002': ['Noche eterna','Dark room','metal',2020,'NightLabel',True],
'AL003': ['Pop hits 2022','Varios','pop',2022,'GlobalBeats',False],
'AL004': ['Alma latina','C. reyes','salsa',2019,'RitmoVivo',True],
'AL005': ['Jazz en casa','The Blue Trio',2021,'BlueNote',False],
'AL006': ['Electronica 5.0','DJ phantom','electronica',2023,'WaveSound',False],
}
album = {
'codigo': 0,
}
catologo = []
print (albumes)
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

def copias_genero(albumes):
    busqueda = input("ingrese el genero musical que busca.")
    for busqueda in albumes:
        print("album encontrado")

def busqueda_precio(albumes,catalogo,p_min,p_max):
    print("2")


def buscar_codigo(album,codigo):
    print("3")

def agregar_album():
    codigo = input("ingrese el codigo")
    if codigo == ' ':
        print("codigo no valido.")
    else:
        titulo = input("ingrese el titulo")
        if titulo == ' ':
            print("no valido")
        else:
            artista = input('ingrese el artista')
            if artista == ' ':
                print("no valido")
            else:
                print("genero")
def eliminar_album():
    print(5)

while True:
    menu()
    opc=input("ingrese su opcion.")
    if opc == "1":
        copias_genero(albumes)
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
