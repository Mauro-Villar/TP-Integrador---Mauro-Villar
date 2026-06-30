import csv
from pathlib import Path

# Se obtiene la carpeta donde esta guardado este archivo main.py.
# Esto evita que se cree otro CSV si el programa se ejecuta desde otra ubicacion.
CARPETA_PROYECTO = Path(__file__).resolve().parent

# Ruta completa del archivo CSV que esta en la misma carpeta que main.py.
ARCHIVO_CSV = CARPETA_PROYECTO / "paises.csv"


def cargar_paises():
    """
    Carga los paises desde el archivo CSV.
    Cada pais se guarda como un diccionario dentro de una lista.
    """
    paises = []

    try:
        with open(ARCHIVO_CSV, "r", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)

            try:
                encabezado = next(lector)
            except StopIteration:
                print("Error: el archivo CSV esta vacio.")
                return paises

            if encabezado != ["nombre", "poblacion", "superficie", "continente"]:
                print("Error: el archivo CSV no tiene las columnas correctas.")
                return paises

            for fila in lector:
                try:
                    if len(fila) != 4:
                        print("Se encontro una fila incompleta. No fue cargada.")
                    else:
                        nombre = fila[0].strip()
                        poblacion = int(fila[1])
                        superficie = int(fila[2])
                        continente = fila[3].strip()

                        if nombre == "" or continente == "":
                            print("Se encontro una fila con campos vacios. No fue cargada.")
                        else:
                            pais = {
                                "nombre": nombre,
                                "poblacion": poblacion,
                                "superficie": superficie,
                                "continente": continente
                            }

                            paises.append(pais)

                except ValueError:
                    print("Se encontro una fila con poblacion o superficie invalida. No fue cargada.")

    except FileNotFoundError:
        print("No se encontro el archivo paises.csv. Se iniciara con una lista vacia.")

    return paises


def guardar_paises(paises):
    """
    Guarda todos los paises en el mismo archivo CSV del proyecto.
    Esto permite conservar los cambios cuando se agrega o actualiza un pais.
    """
    with open(ARCHIVO_CSV, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow(["nombre", "poblacion", "superficie", "continente"])

        for pais in paises:
            escritor.writerow([
                pais["nombre"],
                pais["poblacion"],
                pais["superficie"],
                pais["continente"]
            ])


def pedir_texto(mensaje):
    """
    Pide un texto y valida que no este vacio.
    """
    texto = input(mensaje).strip()

    while texto == "":
        print("Error: este dato no puede quedar vacio.")
        texto = input(mensaje).strip()

    return texto


def pedir_entero(mensaje):
    """
    Pide un numero entero positivo.
    Se usa para poblacion y superficie.
    """
    dato = input(mensaje).strip()

    while not dato.isdigit():
        print("Error: debe ingresar un numero entero positivo.")
        dato = input(mensaje).strip()

    return int(dato)


def mostrar_pais(pais):
    """
    Muestra los datos de un pais.
    """
    print("--------------------------------")
    print("Nombre:", pais["nombre"])
    print("Poblacion:", pais["poblacion"])
    print("Superficie:", pais["superficie"], "km2")
    print("Continente:", pais["continente"])
    print("--------------------------------")


def mostrar_paises(paises):
    """
    Muestra una lista de paises.
    """
    if len(paises) == 0:
        print("No hay paises para mostrar.")
    else:
        for pais in paises:
            mostrar_pais(pais)


def buscar_paises_por_nombre(paises, nombre_buscado):
    """
    Busca paises por nombre.
    Permite coincidencia exacta o parcial.
    """
    encontrados = []

    for pais in paises:
        if nombre_buscado.lower() in pais["nombre"].lower():
            encontrados.append(pais)

    return encontrados


def agregar_pais(paises):
    """
    Agrega un pais nuevo a la lista.
    """
    print("\n--- Agregar pais ---")

    nombre = pedir_texto("Ingrese el nombre del pais: ")

    for pais in paises:
        if pais["nombre"].lower() == nombre.lower():
            print("Error: ese pais ya esta cargado.")
            return

    poblacion = pedir_entero("Ingrese la poblacion: ")
    superficie = pedir_entero("Ingrese la superficie en km2: ")
    continente = pedir_texto("Ingrese el continente: ")

    nuevo_pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }

    paises.append(nuevo_pais)
    guardar_paises(paises)

    print("Pais agregado correctamente.")


def actualizar_pais(paises):
    """
    Actualiza la poblacion y superficie de un pais.
    """
    print("\n--- Actualizar pais ---")

    nombre = pedir_texto("Ingrese el nombre del pais que desea actualizar: ")
    encontrados = buscar_paises_por_nombre(paises, nombre)

    if len(encontrados) == 0:
        print("No se encontraron paises con ese nombre.")
    elif len(encontrados) > 1:
        print("Se encontro mas de un pais. Ingrese un nombre mas especifico.")
        mostrar_paises(encontrados)
    else:
        pais = encontrados[0]

        print("Pais encontrado:")
        mostrar_pais(pais)

        nueva_poblacion = pedir_entero("Ingrese la nueva poblacion: ")
        nueva_superficie = pedir_entero("Ingrese la nueva superficie en km2: ")

        pais["poblacion"] = nueva_poblacion
        pais["superficie"] = nueva_superficie

        guardar_paises(paises)

        print("Pais actualizado correctamente.")


def buscar_pais(paises):
    """
    Pide un nombre y muestra los paises encontrados.
    """
    print("\n--- Buscar pais ---")

    nombre = pedir_texto("Ingrese el nombre o parte del nombre del pais: ")
    encontrados = buscar_paises_por_nombre(paises, nombre)

    if len(encontrados) == 0:
        print("No se encontraron resultados.")
    else:
        mostrar_paises(encontrados)


def filtrar_por_continente(paises):
    """
    Muestra los paises que pertenecen a un continente.
    """
    print("\n--- Filtrar por continente ---")

    continente = pedir_texto("Ingrese el continente: ")
    encontrados = []

    for pais in paises:
        if pais["continente"].lower() == continente.lower():
            encontrados.append(pais)

    if len(encontrados) == 0:
        print("No se encontraron paises para ese continente.")
    else:
        mostrar_paises(encontrados)


def filtrar_por_poblacion(paises):
    """
    Muestra paises cuya poblacion este dentro de un rango.
    """
    print("\n--- Filtrar por rango de poblacion ---")

    minimo = pedir_entero("Ingrese la poblacion minima: ")
    maximo = pedir_entero("Ingrese la poblacion maxima: ")

    if minimo > maximo:
        print("Error: el valor minimo no puede ser mayor al maximo.")
        return

    encontrados = []

    for pais in paises:
        if pais["poblacion"] >= minimo and pais["poblacion"] <= maximo:
            encontrados.append(pais)

    if len(encontrados) == 0:
        print("No se encontraron paises en ese rango de poblacion.")
    else:
        mostrar_paises(encontrados)


def filtrar_por_superficie(paises):
    """
    Muestra paises cuya superficie este dentro de un rango.
    """
    print("\n--- Filtrar por rango de superficie ---")

    minimo = pedir_entero("Ingrese la superficie minima: ")
    maximo = pedir_entero("Ingrese la superficie maxima: ")

    if minimo > maximo:
        print("Error: el valor minimo no puede ser mayor al maximo.")
        return

    encontrados = []

    for pais in paises:
        if pais["superficie"] >= minimo and pais["superficie"] <= maximo:
            encontrados.append(pais)

    if len(encontrados) == 0:
        print("No se encontraron paises en ese rango de superficie.")
    else:
        mostrar_paises(encontrados)


def menu_filtros(paises):
    """
    Muestra el menu de filtros.
    """
    opcion = ""

    while opcion != "0":
        print("\n--- Menu de filtros ---")
        print("1. Filtrar por continente")
        print("2. Filtrar por rango de poblacion")
        print("3. Filtrar por rango de superficie")
        print("0. Volver")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            filtrar_por_continente(paises)
        elif opcion == "2":
            filtrar_por_poblacion(paises)
        elif opcion == "3":
            filtrar_por_superficie(paises)
        elif opcion == "0":
            print("Volviendo al menu principal...")
        else:
            print("Opcion invalida.")


def obtener_nombre(pais):
    """
    Devuelve el nombre de un pais.
    Se usa para ordenar sin utilizar lambda.
    """
    return pais["nombre"]


def obtener_poblacion(pais):
    """
    Devuelve la poblacion de un pais.
    Se usa para ordenar sin utilizar lambda.
    """
    return pais["poblacion"]


def obtener_superficie(pais):
    """
    Devuelve la superficie de un pais.
    Se usa para ordenar sin utilizar lambda.
    """
    return pais["superficie"]


def ordenar_paises(paises):
    """
    Ordena los paises por nombre, poblacion o superficie.
    """
    print("\n--- Ordenar paises ---")
    print("1. Ordenar por nombre")
    print("2. Ordenar por poblacion")
    print("3. Ordenar por superficie")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        funcion_orden = obtener_nombre
    elif opcion == "2":
        funcion_orden = obtener_poblacion
    elif opcion == "3":
        funcion_orden = obtener_superficie
    else:
        print("Opcion invalida.")
        return

    print("1. Ascendente")
    print("2. Descendente")

    tipo_orden = input("Seleccione el tipo de orden: ").strip()

    if tipo_orden == "1":
        paises_ordenados = sorted(paises, key=funcion_orden)
        mostrar_paises(paises_ordenados)
    elif tipo_orden == "2":
        paises_ordenados = sorted(paises, key=funcion_orden, reverse=True)
        mostrar_paises(paises_ordenados)
    else:
        print("Opcion invalida.")


def mostrar_estadisticas(paises):
    """
    Calcula y muestra estadisticas basicas.
    """
    print("\n--- Estadisticas ---")

    if len(paises) == 0:
        print("No hay paises cargados para calcular estadisticas.")
        return

    pais_mayor_poblacion = paises[0]
    pais_menor_poblacion = paises[0]
    suma_poblacion = 0
    suma_superficie = 0
    cantidad_por_continente = {}

    for pais in paises:
        suma_poblacion = suma_poblacion + pais["poblacion"]
        suma_superficie = suma_superficie + pais["superficie"]

        if pais["poblacion"] > pais_mayor_poblacion["poblacion"]:
            pais_mayor_poblacion = pais

        if pais["poblacion"] < pais_menor_poblacion["poblacion"]:
            pais_menor_poblacion = pais

        continente = pais["continente"]

        if continente in cantidad_por_continente:
            cantidad_por_continente[continente] = cantidad_por_continente[continente] + 1
        else:
            cantidad_por_continente[continente] = 1

    promedio_poblacion = suma_poblacion / len(paises)
    promedio_superficie = suma_superficie / len(paises)

    print("Pais con mayor poblacion:", pais_mayor_poblacion["nombre"], "-", pais_mayor_poblacion["poblacion"])
    print("Pais con menor poblacion:", pais_menor_poblacion["nombre"], "-", pais_menor_poblacion["poblacion"])
    print("Promedio de poblacion:", round(promedio_poblacion, 2))
    print("Promedio de superficie:", round(promedio_superficie, 2), "km2")

    print("\nCantidad de paises por continente:")

    for continente in cantidad_por_continente:
        print(continente + ":", cantidad_por_continente[continente])


def mostrar_menu():
    """
    Muestra el menu principal.
    """
    print("\n========= SISTEMA DE GESTION DE PAISES =========")
    print("1. Agregar pais")
    print("2. Actualizar pais")
    print("3. Buscar pais por nombre")
    print("4. Filtrar paises")
    print("5. Ordenar paises")
    print("6. Mostrar estadisticas")
    print("7. Mostrar todos los paises")
    print("0. Salir")


def main():
    """
    Funcion principal del programa.
    Carga los datos y mantiene activo el menu hasta que el usuario decida salir.
    """
    paises = cargar_paises()
    opcion = ""

    while opcion != "0":
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            agregar_pais(paises)
        elif opcion == "2":
            actualizar_pais(paises)
        elif opcion == "3":
            buscar_pais(paises)
        elif opcion == "4":
            menu_filtros(paises)
        elif opcion == "5":
            ordenar_paises(paises)
        elif opcion == "6":
            mostrar_estadisticas(paises)
        elif opcion == "7":
            mostrar_paises(paises)
        elif opcion == "0":
            print("Programa finalizado.")
        else:
            print("Opcion invalida. Intente nuevamente.")


main()
