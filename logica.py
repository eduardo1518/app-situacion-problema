# logica.py: los cálculos y los textos de tu app.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar

ARCHIVO = "accidentes_juarez.csv"
filas = cargar(ARCHIVO)


# ---------- TU APP ----------

nombre_app = "Juárez-Traffic"
descripcion_app = "Aplicación para conocer cuándo es más seguro manejar en Ciudad Juárez y cómo suceden los accidentes de tránsito."

persona = "Conductores de Ciudad Juárez"
quien_es = "Todas las personas que manejan cualquier tipo de automóvil o vehículo en Ciudad Juárez."
decision = "Conocer qué días tienen menos accidentes, con qué clima hay más accidentes y cuáles son los accidentes más comunes para tomar mejores decisiones al manejar."


# ---------- FUNCIÓN QUE USAN LAS 3 PREGUNTAS ----------

def contar(campo, opcion):
    total = 0
    for registro in filas:
        if registro.get(campo) == opcion:
            total += 1
    return total


def calcular_valores(campo, opciones):
    valores = []
    for opcion in opciones:
        valores.append(contar(campo, opcion))
    return valores


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Qué día es más seguro salir a manejar en Ciudad Juárez?"

opciones_grafica_1 = ["Lunes", "Martes", "Miércoles", "Jueves",
                      "Viernes", "Sábado", "Domingo"]
valores_grafica_1 = calcular_valores("dia_semana", opciones_grafica_1)
titulo_grafica_1 = "Cantidad de accidentes por día de la semana"

menor = min(valores_grafica_1)
dia_menor = opciones_grafica_1[valores_grafica_1.index(menor)]

respuesta_1 = "El día con menos accidentes registrados es " + dia_menor + " con " + str(menor) + " accidentes."

pasos_1 = [
    "Se revisaron los " + str(len(filas)) + " registros de accidentes de la base de datos.",
    "Se agruparon los accidentes según el día de la semana.",
    "Se contó la cantidad de accidentes registrados en cada día.",
    "Se compararon los resultados y se identificó el " + dia_menor.lower() + " como el día con menos accidentes."
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿Con qué clima hay más accidentes en Ciudad Juárez?"

opciones_grafica_2 = ["Lluvia", "Tormenta eléctrica", "Polvo", "Niebla"]
titulo_grafica_2 = "Accidentes registrados por condición climática"


def contar_lluvia():
    total = 0
    for registro in filas:
        lluvia = registro.get("lluvia_mm")
        if lluvia is not None and float(lluvia) > 0:
            total += 1
    return total


valores_grafica_2 = [
    contar_lluvia(),
    contar("tormenta_electrica", "Sí"),
    contar("polvo", "Sí"),
    contar("niebla", "Sí")
]

mayor_clima = max(valores_grafica_2)
clima_mayor = opciones_grafica_2[valores_grafica_2.index(mayor_clima)]

respuesta_2 = "El clima con más accidentes registrados es " + clima_mayor.lower() + " con " + str(mayor_clima) + " accidentes."

pasos_2 = [
    "Se revisaron las columnas de clima de la base de datos: lluvia_mm, tormenta_electrica, polvo y niebla.",
    "Se contaron los accidentes con lluvia (más de 0 mm), tormenta eléctrica, polvo y niebla.",
    "Se compararon las cantidades de cada condición climática.",
    "Se identificó la condición con más accidentes. Un mismo accidente puede tener más de una condición a la vez."
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Cuál es el tipo de accidente más común en Ciudad Juárez?"

opciones_grafica_3 = []
for fila in filas:
    tipo = fila.get("tipo_accidente")
    if tipo is not None and tipo not in opciones_grafica_3:
        opciones_grafica_3.append(tipo)

valores_grafica_3 = calcular_valores("tipo_accidente", opciones_grafica_3)
titulo_grafica_3 = "Cantidad de accidentes por tipo"

mayor = max(valores_grafica_3)
tipo_mayor = opciones_grafica_3[valores_grafica_3.index(mayor)]

respuesta_3 = "El accidente más común es " + str(tipo_mayor) + " con " + str(mayor) + " registros."

pasos_3 = [
    "Se revisaron todos los registros de accidentes.",
    "Se identificaron los diferentes tipos de accidentes registrados.",
    "Se contó cuántas veces apareció cada tipo de accidente.",
    "Se compararon las cantidades para encontrar el más frecuente."
]