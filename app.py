import streamlit as st

# 1. EL ARCHIVADOR (Nuestra base de datos de preguntas)
# Cada bloque entre { } es una pregunta distinta. Cada pregunta es un diccionario de 3 entradas (texto, opciones, correcta).
# Creamos la lista de preguntas:
preguntas = [
   
    {
        "texto": "¿Quieniiii es el mejor jugador de la historia del futbol?",
        "opciones": ["Messi", "Crstiano", "Maradona", "Pelé"],
        "correcta": "Messi"
    },



    {
        "texto": "¿Quien invento el primer ordenador?",
        "opciones": ["Charles Babbage", "Un alien", "Donald Trump"],
        "correcta": "Charles Babbage"
    },
   
    {
   
        "texto": "¿Cuando se descubrio América?",
        "opciones": ["1492", "2012", "652", "1700"],
        "correcta": "1492"
    },

    {
        "texto": "¿Quien fue el primer presidente de Estados Unidos?",
        "opciones": ["Washington", "Jhon Adams", "Donald Trump"],
        "correcta": "Washington"
    },

    {
        "texto": "¿Cuando fue el primer mundial de futbol?",
        "opciones": ["1930", "1990", "1958"],
        "correcta": "1930"
    },

    {
        "texto": "¿Quien invento la bombilla?",
        "opciones": ["Thomas Alva Edison", "LeBron James", "Nikola Tesla ", "1700"],
        "correcta": "Thomas Alva Edison"
    },

     {
        "texto": "¿Cuando fue la primera guerra mundial?",
        "opciones": ["1914", "2026", "Nunca sucedió"],
        "correcta": "1914"
     },

     {
        "texto": "¿Cual es el pais mas grande del mundo?",
        "opciones": ["Rusia", "La India", "China", "Brasil"],
        "correcta": "Rusia"
     },

     {

       "texto": "¿Quien es la persona más millonaria del mundo?",
        "opciones": ["Elon Musk", "Jeff Bezos", "Bill Gates",],
        "correcta": "Elon Musk"
     },
   

]


# Configuración visual de la página
st.title("🎓 Examen de Kevin-vk")
st.write("Responde a las preguntas y pulsa el botón al final para saber tu nota.")

# 2. EL FORMULARIO (Agrupamos todo para que no se recargue la web a cada clic)
# Eso se consigue con el comando with

with st.form("quiz_form"):

    # Aquí guardaremos las respuestas que elija el alumno. Será una lista.
    respuestas_usuario = []
   
    # Recorremos el archivador usando un bucle 'for' para crear las preguntas
    for pregunta in preguntas:
        st.subheader(pregunta["texto"]) # Ponemos el texto de la pregunta

        # Creamos los botones de opción (radio)
        eleccion = st.radio("Elige una opción:", pregunta["opciones"], key=pregunta["texto"])

        # Guardamos la elección en nuestra lista usando append ()
        respuestas_usuario.append(eleccion)
        st.write("---") # Una línea para separar preguntas

    # Botón obligatorio para cerrar el formulario
    boton_enviar = st.form_submit_button("Entregar Examen")

# 3. LA CORRECCIÓN (Solo ocurre cuando pulsamos el botón)
if boton_enviar:
    aciertos = 0
    # Total es número de preguntas (usa el método len)
    total = len(preguntas)

    # Comparamos las respuestas del usuario con las 'correctas' del archivador
    for i in range(total):
        if respuestas_usuario[i] == preguntas[i]["correcta"]:
            aciertos = aciertos + 1

    # Calculamos la nota sobre 10
    nota = round ((aciertos / total) * 10, 2)

    # Mostramos el resultado con colores
    st.divider()
    st.header(f"Resultado final: {nota} / 10")

    if nota < 2:
        st.success(f"¡Muy insuficiente! Has suspendidos con {aciertos} aciertos.")
   
    elif 3 <= nota < 5:
        st.success(f"¡Insuficiente! Has suspendidos con {aciertos} aciertos.")

    elif 5 <= nota < 6:
        st.success(f"¡Suficiente! Has aprobado con {aciertos} aciertos.")

    elif 6 <= nota < 7:
        st.success(f"¡Bien! Has aprobado con {aciertos} aciertos.")

    elif 7 <= nota < 9:
        st.success(f"¡Notable! Has aprobado con {aciertos} aciertos.")  

    elif 9 <= nota < 10:
        st.success(f"¡Sobresaliente! Has aprobado con {aciertos} aciertos.")
        st.balloons() # ¡Efecto de globos!

    elif nota >= 10:
        st.success(f"¡Excelente! Has aprobado con {aciertos} aciertos.")  
        st.balloons() # ¡Efecto de globos!
