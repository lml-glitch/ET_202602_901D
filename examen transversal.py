
albumes = {
'AL001': ['Tierra y mar', 'Los porteños','rock',2018,'SonidoSur',True],
'AL002': ['Noche eterna','Dark room','metal',2020,'NightLabel',True],
'AL003': ['Pop hits 2022','Varios','pop',2022,'GlobalBeats',False],
'AL004': ['Alma latina','C. reyes','salsa',2019,'RitmoVivo',True],
'AL005': ['Jazz en casa','The Blue Trio',2021,'BlueNote',False],
'AL006': ['Electronica 5.0','DJ phantom','electronica',2023,'WaveSound',False],
}
catologo = {
'AL001': [9990,8],
'AL002': [11990,0],
'AL003': [7990, 15],
'AL004': [9990,4],
'AL005': [13990,2],
'AL006': [8990,7],
}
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
        if busqueda in albumes:
            print(f"albumes de {busqueda} encontrados")
            print(catologo)
        else:
            print("albumes no econtrados")

def busqueda_precio(albumes,catalogo,p_min,p_max):
    try:
        p_min = int(input("ingrese el precio minimo"))
        if p_min < 0:
            print("error, no puede ser un numero menor a 0")
        else:
            print(f"el precio minimo ingresado es de {p_min}")
            p_max = int(input("ingrese el precio maximo"))
            if p_max < 0:
                print("el precio maximo no puede ser 0")
            else:
                print(f"el precio maximo es de {p_max}")
    except ValueError:
        print("error")
        for p_min in catalogo(range(p_max)):
            if albumes in p_min:
                print("albumes encontrados en el precio minimo")
                print(p_min == catologo)


def buscar_codigo(albumes):
    codigo = input("ingrese el codigo a buscar")
    for codigo in albumes:
        if codigo in albumes:
            print("codigo encontrado")
            print(albumes[0])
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
                genero=input("Ingrese el genero")
                if genero == ' ':
                    print("no valido")
                else:
                    try:
                        año_lanzamiento =int(input("ingrese el año de lanzamiento."))
                        if año_lanzamiento > 0:
                            print("error, año no valido.")
                    except ValueError:
                        print("solo puede colocar numeros.")
                    else:
                        sello_discografico =input("ingrese el nombre.")
                        if sello_discografico == " ":
                            print("nombre no valido.")
                        else:
                            es_nacional = input("es nacional? s/n")
                            if es_nacional == ("s"):
                                es_nacional = True
                            elif es_nacional == ("n"):
                                es_nacional = False
                            else:
                                print("invalido")
                            try:
                                precio = int(input("ingrese el precio"))
                                if precio < 0:
                                    print("precio no valido")
                                else:
                                    print("precio valido")
                            except ValueError:
                                print("error")
                            try:
                                copias =int(input("ingrese la cantidad de copias"))
                                if copias < 0:
                                    print("no puede ser un numero menor a 0")
                                elif copias >= 0:
                                    print("numero de copias valido")
                            except ValueError:
                                print("error")
                            albumes.append['codigo':codigo,'titulo':titulo,'artista':artista,'genero':genero,
                                           'año_lanzamiento':año_lanzamiento,'sello_discografico':sello_discografico,
                                           'es_nacional':es_nacional,]
                            catologo.append['codigo':codigo,'precio': precio, 'copias':copias]
def eliminar_album(albumes):
    code = input("ingrese el nombre del album a eliminar")
    for code in albumes:
        if code in albumes:
            print("album encontrado")
            seguro=input("seguro que desea eliminar el album?")
            if seguro == "s":
                print("elimando album")
                albumes.remove()
            elif seguro == "n":
                print("no se eliminara el album")
            else:
                print("opcion no valida")
        else:
            print("album no encontrado")

while True:
    menu()
    opc=input("ingrese su opcion.")
    if opc == "1":
        copias_genero(albumes)
    elif opc == "2":
        busqueda_precio(albumes)
    elif opc ==  "3":
        buscar_codigo(albumes)
    elif opc == "4":
        agregar_album(albumes,catologo)
    elif opc == "5":
        eliminar_album(albumes,catologo)
    elif opc == "6":
        print("programa finalizado.")
        break
    else:
        print("opcion incorrecta")
