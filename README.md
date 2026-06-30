# TPI Programacion 1 - Gestion de Datos de Paises

## Descripcion

Este proyecto es una aplicacion de consola desarrollada en Python para gestionar informacion de paises.

El programa permite leer datos desde un archivo CSV, agregar paises, actualizar datos, buscar, filtrar, ordenar y mostrar estadisticas basicas.

## Estructura de datos utilizada

El sistema trabaja con una lista llamada `paises`.

Dentro de esa lista, cada pais se guarda como un diccionario.

Ejemplo:

```python
{
    "nombre": "Argentina",
    "poblacion": 45376763,
    "superficie": 2780400,
    "continente": "America"
}
```

Esta estructura permite guardar varios datos relacionados dentro de un mismo elemento.

## Datos utilizados

Cada pais contiene:

- Nombre
- Poblacion
- Superficie en km2
- Continente

## Funcionalidades

- Agregar un pais.
- Actualizar poblacion y superficie de un pais.
- Buscar pais por nombre, con coincidencia parcial o exacta.
- Filtrar por continente.
- Filtrar por rango de poblacion.
- Filtrar por rango de superficie.
- Ordenar por nombre, poblacion o superficie.
- Mostrar estadisticas:
  - Pais con mayor poblacion.
  - Pais con menor poblacion.
  - Promedio de poblacion.
  - Promedio de superficie.
  - Cantidad de paises por continente.

## Validaciones

El programa valida:

- Que no se ingresen campos vacios.
- Que poblacion y superficie sean numeros enteros positivos.
- Que los rangos ingresados sean correctos.
- Que el archivo CSV tenga el formato esperado.
- Que las busquedas sin resultados no generen errores.

## Como ejecutar el programa

1. Descargar o clonar el repositorio.
2. Verificar que `main.py` y `paises.csv` esten en la misma carpeta.
3. Abrir una terminal en la carpeta del proyecto.
4. Ejecutar:

```bash
python main.py
```

## Ejemplo de uso

Al iniciar el programa se muestra el siguiente menu:

```text
========= SISTEMA DE GESTION DE PAISES =========
1. Agregar pais
2. Actualizar pais
3. Buscar pais por nombre
4. Filtrar paises
5. Ordenar paises
6. Mostrar estadisticas
7. Mostrar todos los paises
0. Salir
```

El usuario selecciona una opcion y el sistema realiza la operacion correspondiente.

## Decisiones tecnicas

Se decidio usar una lista de diccionarios porque permite trabajar de forma simple con varios paises y sus datos.

Se dividio el programa en funciones para que cada parte tenga una responsabilidad concreta, por ejemplo agregar, buscar, filtrar, ordenar o mostrar estadisticas.

Tambien se utilizo lectura y escritura de archivos CSV para que los datos puedan mantenerse guardados aunque el programa finalice.

## Integrantes

- Mauro Villar


## Video demostrativo

https://drive.google.com/file/d/1jpTkgQntgtGp8G0yYdxRzKr6djEKns8l/view?usp=sharing

## Documentacion PDF

https://drive.google.com/drive/folders/1nRpiWZguB7ZKojc8hsE9im2o2i35YQZO?usp=drive_link

## Ajuste importante del archivo CSV

El programa usa la carpeta donde se encuentra `main.py` para leer y guardar el archivo `paises.csv`.
Esto evita que se cree otro CSV por error cuando el programa se ejecuta desde otra ubicacion.
