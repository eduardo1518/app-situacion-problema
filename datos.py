import os
import csv


def tipo_de_columna(valores):
    tipo = "entero"
    hay_datos = False
    for valor in valores:
        if valor == "" or valor is None:
            continue
        hay_datos = True
        try:
            int(valor)
        except ValueError:
            try:
                float(valor)
                tipo = "decimal"
            except ValueError:
                return "texto"
    return tipo if hay_datos else "texto"


def convertir(valor, tipo):
    if valor == "" or valor is None:
        return None
    if tipo == "entero":
        return int(valor)
    if tipo == "decimal":
        return float(valor)
    return valor


def cargar(nombre):
    if nombre == "":
        raise ValueError("Falta el nombre del archivo: en logica.py, ARCHIVO debe tener el nombre del CSV de la base de datos que te fue asignada.")
    
    carpeta = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(carpeta, "bases_de_datos", nombre)
    if not os.path.isfile(ruta):
        ruta = os.path.join(carpeta, nombre)
    if not os.path.isfile(ruta):
        raise FileNotFoundError(f"No hay un archivo llamado '{nombre}' en el repositorio. Asegúrate de subirlo a GitHub.")

    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        lector = csv.reader(archivo)
        columnas = next(lector)
        renglones = [renglon for renglon in lector if any(celda.strip() != "" for celda in renglon)]

    tipos = []
    for i in range(len(columnas)):
        valores = [renglon[i].strip() if i < len(renglon) else "" for renglon in renglones]
        tipos.append(tipo_de_columna(valores))

    filas = []
    for renglon in renglones:
        fila = {}
        for i in range(len(columnas)):
            val = renglon[i].strip() if i < len(renglon) else ""
            fila[columnas[i].strip()] = convertir(val, tipos[i])
        filas.append(fila)
    return filas