def mostrarMenu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1. Unidades por categoria")
    print("2. Busqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar  herramienta")
    print("6. Salir")



def leerOpcion():
    estadoMenu = 0
    opcionElegida = 0
    while estadoMenu == 0:
        try:
            opcionElegida = int(input("Ingrese opcion: "))
            if 1 <= opcionElegida <= 6:
                estadoMenu = 1
            else:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")
    return opcionElegida

def existeCodigo(baseDatos, codigoBuscado):
    codigoLimpio = codigoBuscado.strip().upper()
    for claveActual in baseDatos:
        if claveActual.upper() == codigoLimpio:
            return True
    return False

def contarPorCategoria(catalogoItems, stockItems, categoriaFiltro):
    categoriaLimpia = categoriaFiltro.strip().lower()
    sumaUnidades = 0
    for codigoItem, fichaItem in catalogoItems.items():
        if fichaItem[1].lower() == categoriaLimpia:
            if existeCodigo(stockItems, codigoItem):
                sumaUnidades += stockItems[codigoItem][1]
    print(f"El total de unidades disponibles es: {sumaUnidades}")


def buscarRangoPrecio(catalogoItems, stockItems, precioMin, precioMax):
    resultadosItems = []
    for codigoItem, datosStock in stockItems.items():
        valorActual = datosStock[0]
        cantidadActual = datosStock[1]
        if precioMin <= valorActual <= precioMax and cantidadActual != 0:
            if existeCodigo(catalogoItems, codigoItem):
                nombreItem = catalogoItems[codigoItem][0]
                resultadosItems.append(f"{nombreItem}--{codigoItem}")

    if len(resultadosItems) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        resultadosItems.sort(key=str.lower)
        print(f"Las herramientas encontradas son: {resultadosItems}")

def cambiarPrecio(stockItems, codigoItem, precioNuevo):
    codigoLimpio = codigoItem.strip().upper()
    if existeCodigo(stockItems, codigoLimpio):
        stockItems[codigoLimpio][0] = precioNuevo
        return True
    return False


def validarTexto(textoEntrada):
    return len(textoEntrada.strip()) > 0


def validarElectrica(textoElectrica):
    limpio = textoElectrica.strip().lower()
    return limpio == "s" or limpio == "n"



def validarPrecio(precioValor):
    return precioValor > 0



def validarUnidades(unidadesValor):
    return unidadesValor >= 0


def insertarHerramienta(
    catalogoItems,
    stockItems,
    codigoItem,
    nombreItem,
    categoriaItem,
    subcategoriaItem,
    marcaItem,
    paisItem,
    esElectricaFlag,
    precioItem,
    unidadesItem,
):

    codigoLimpio = codigoItem.strip().upper()
    if existeCodigo(catalogoItems, codigoLimpio) or existeCodigo(stockItems, codigoLimpio):
        return False

    catalogoItems[codigoLimpio] = [
        nombreItem,
        categoriaItem,
        subcategoriaItem,
        marcaItem,
        paisItem,
        esElectricaFlag,
    ]

    stockItems[codigoLimpio] = [precioItem, unidadesItem]
    return True


def borrarHerramienta(catalogoItems, stockItems, codigoItem):
    codigoLimpio = codigoItem.strip().upper()
    if existeCodigo(catalogoItems, codigoLimpio) and existeCodigo(stockItems, codigoLimpio):
        catalogoItems.pop(codigoLimpio)
        stockItems.pop(codigoLimpio)
        return True
    return False



def iniciarSistema():
    catalogoItems = {
        "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
        "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
        "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
        "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
        "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True],
    }


    stockItems = {
        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4],
    }

    seguirEjecutando = True
    while seguirEjecutando:
        mostrarMenu()
        opcionMenu = leerOpcion()

        if opcionMenu == 1:
            categoriaConsulta = input("Ingrese categoria a consultar: ")
            contarPorCategoria(catalogoItems, stockItems, categoriaConsulta)


        elif opcionMenu == 2:
            rangoListo = False
            precioMinimo = 0
            precioMaximo = 0
            while not rangoListo:
                try:
                    precioMinimo = int(input("Ingrese precio minimo: "))
                    precioMaximo = int(input("Ingrese precio maximo: "))
                    if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                        print(
                            "El precio minimo debe ser mayor o igual a cero "
                            "y menor o igual al precio maximo"
                        )
                    else:
                        rangoListo = True
                except ValueError:
                    print("Debe ingresar valores enteros")
            buscarRangoPrecio(catalogoItems, stockItems, precioMinimo, precioMaximo)


        elif opcionMenu == 3:
            repetirCambio = True
            while repetirCambio:
                codigoEntrada = input("Ingrese codigo de la herramienta: ").strip().upper()
                precioValido = False
                nuevoValor = 0
                while not precioValido:
                    try:
                        nuevoValor = int(input("Ingrese nuevo precio: "))
                        if nuevoValor > 0:
                            precioValido = True
                        else:
                            print("El precio debe ser un numero entero mayor que cero")
                    except ValueError:
                        print("Debe ingresar un valor entero")

                if cambiarPrecio(stockItems, codigoEntrada, nuevoValor):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")

                
                confirmacionLista = False
                while not confirmacionLista:
                    seguirCambio = input("Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if seguirCambio == "s":
                        confirmacionLista = True
                    elif seguirCambio == "n":
                        confirmacionLista = True
                        repetirCambio = False
                    else:
                        print("Debe ingresar 's' o 'n'")


        elif opcionMenu == 4:
            todoBien = True
            nombreHerramienta = ""
            categoriaHerramienta = ""
            subcategoriaHerramienta = ""
            marcaHerramienta = ""
            paisOrigen = ""
            esElectricaBool = False
            precioHerramienta = 0
            unidadesHerramienta = 0

            codigoEntrada = input("Ingrese codigo de la herramienta: ").strip().upper()
            if not validarTexto(codigoEntrada):
                print("Error: el codigo no puede estar vacio ni contener solo espacios.")
                todoBien = False

            if todoBien:
                nombreHerramienta = input("Ingrese nombre: ").strip()
                if not validarTexto(nombreHerramienta):
                    print("Error: el nombre no puede estar vacio ni contener solo espacios.")
                    todoBien = False

            if todoBien:
                categoriaHerramienta = input("Ingrese categoria: ").strip()
                if not validarTexto(categoriaHerramienta):
                    print("Error: la categoria no puede estar vacia ni contener solo espacios.")
                    todoBien = False

            if todoBien:
                subcategoriaHerramienta = input("Ingrese subcategoria: ").strip()
                if not validarTexto(subcategoriaHerramienta):
                    print("Error: la subcategoria no puede estar vacia ni contener solo espacios.")
                    todoBien = False

            if todoBien:
                marcaHerramienta = input("Ingrese marca: ").strip()
                if not validarTexto(marcaHerramienta):
                    print("Error: la marca no puede estar vacia ni contener solo espacios.")
                    todoBien = False

            if todoBien:
                paisOrigen = input("Ingrese pais de origen: ").strip()
                if not validarTexto(paisOrigen):
                    print("Error: el pais de origen no puede estar vacio ni contener solo espacios.")
                    todoBien = False

            if todoBien:
                textoElectrica = input("Es electrica? (s/n): ").strip().lower()
                if not validarElectrica(textoElectrica):
                    print("Error: debe ingresar 's' o 'n'.")
                    todoBien = False
                else:
                    esElectricaBool = textoElectrica == "s"

            if todoBien:
                try:
                    precioHerramienta = int(input("Ingrese precio: "))
                    if not validarPrecio(precioHerramienta):
                        print("Error: el precio debe ser un numero entero mayor que cero.")
                        todoBien = False
                except ValueError:
                    print("Error: el precio debe ser un numero entero.")
                    todoBien = False

            if todoBien:
                try:
                    unidadesHerramienta = int(input("Ingrese unidades: "))
                    if not validarUnidades(unidadesHerramienta):
                        print("Error: las unidades deben ser un numero entero mayor o igual a cero.")
                        todoBien = False
                except ValueError:
                    print("Error: las unidades deben ser un numero entero.")
                    todoBien = False

            if todoBien:
                if insertarHerramienta(
                    catalogoItems,
                    stockItems,
                    codigoEntrada,
                    nombreHerramienta,
                    categoriaHerramienta,
                    subcategoriaHerramienta,
                    marcaHerramienta,
                    paisOrigen,
                    esElectricaBool,
                    precioHerramienta,
                    unidadesHerramienta,
                ):
                    print("Herramienta agregada")
                else:
                    print("El codigo ya existe")

        elif opcionMenu == 5:
            codigoEntrada = input("Ingrese codigo de la herramienta: ").strip().upper()
            if borrarHerramienta(catalogoItems, stockItems, codigoEntrada):
                print("Herramienta eliminada")
            else:
                print("El codigo no existe")

        elif opcionMenu == 6:
            print("Programa finalizado.")
            seguirEjecutando = False


InicioDeSistema()