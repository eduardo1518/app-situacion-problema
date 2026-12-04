import streamlit as st

if not st.runtime.exists():
    import sys
    from streamlit.web import cli
    sys.argv = ["streamlit", "run", __file__, "--server.runOnSave", "true", "--server.showEmailPrompt", "false"]
    sys.exit(cli.main())

import logica

st.set_page_config(page_title=logica.nombre_app, layout="wide")


def grafica(titulo, opciones, valores, nombre_opciones, nombre_valores):
    if len(opciones) == 0:
        return
    st.subheader(titulo)
    if len(opciones) != len(valores):
        st.warning(f"La gráfica no se puede dibujar: en logica.py, {nombre_opciones} tiene {len(opciones)} "
                   f"elementos y {nombre_valores} tiene {len(valores)}. Deben tener los mismos.")
        return
    etiquetas = [str(opcion) for opcion in opciones]
    st.bar_chart({"Opción": etiquetas, "Valor": valores}, x="Opción", y="Valor", sort=False)


def pasos(lista):
    st.subheader("Cómo se calculó")
    texto = ""
    for numero, paso in enumerate(lista, start=1):
        texto += f"{numero}. {paso}\n"
    st.markdown(texto)


def pagina_de_pregunta(numero, pregunta, respuesta, titulo, opciones, valores, lista_de_pasos):
    st.caption(f"PREGUNTA {numero}")
    st.title(pregunta)
    with st.container(border=True):
        st.caption("RESPUESTA")
        st.header(respuesta)
    grafica(titulo, opciones, valores, f"opciones_grafica_{numero}", f"valores_grafica_{numero}")
    pasos(lista_de_pasos)


def inicio():
    st.title(logica.nombre_app)
    st.markdown(f"*{logica.descripcion_app}*")
    st.divider()

    columna_1, columna_2, columna_3 = st.columns(3)
    with columna_1:
        st.caption(logica.pregunta_1)
        st.subheader(logica.respuesta_1)
    with columna_2:
        st.caption(logica.pregunta_2)
        st.subheader(logica.respuesta_2)
    with columna_3:
        st.caption(logica.pregunta_3)
        st.subheader(logica.respuesta_3)

    st.divider()
    st.caption(f"La app analiza las {len(logica.filas)} filas de {logica.ARCHIVO}.")


def pregunta_1():
    pagina_de_pregunta(1, logica.pregunta_1, logica.respuesta_1,
                       getattr(logica, "titulo_grafica_1", ""),
                       getattr(logica, "opciones_grafica_1", []),
                       getattr(logica, "valores_grafica_1", []),
                       logica.pasos_1)


def pregunta_2():
    pagina_de_pregunta(2, logica.pregunta_2, logica.respuesta_2,
                       getattr(logica, "titulo_grafica_2", ""),
                       getattr(logica, "opciones_grafica_2", []),
                       getattr(logica, "valores_grafica_2", []),
                       logica.pasos_2)


def pregunta_3():
    pagina_de_pregunta(3, logica.pregunta_3, logica.respuesta_3,
                       getattr(logica, "titulo_grafica_3", ""),
                       getattr(logica, "opciones_grafica_3", []),
                       getattr(logica, "valores_grafica_3", []),
                       logica.pasos_3)


pagina = st.navigation([
    st.Page(inicio, title="Inicio", default=True),
    st.Page(pregunta_1, title="Pregunta 1"),
    st.Page(pregunta_2, title="Pregunta 2"),
    st.Page(pregunta_3, title="Pregunta 3"),
])

with st.sidebar:
    with st.container(border=True):
        st.caption("ESTA APP ES PARA")
        st.markdown(f"**{logica.persona}**")
        st.write(logica.quien_es)
        st.caption("SU DECISIÓN")
        st.write(logica.decision)

pagina.run()