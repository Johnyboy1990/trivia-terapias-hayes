import streamlit as st

# -------------------- Preguntas --------------------
cuestionario = [
    {
        "pregunta": "¿Cuál fue el objetivo principal y la reacción histórica que definió a la 'primera ola' de la terapia conductual?",
        "opciones": [
            "Integrar el pensamiento y la emoción como causas principales de la conducta.",
            "Rebelarse contra las tradiciones clínicas no empíricas (como el psicoanálisis) enfocándose en principios de condicionamiento y cambio directo de conducta.",
            "Utilizar la meditación y la aceptación para reducir el estrés.",
            "Analizar los sueños y los deseos inconscientes para sanar traumas."
        ],
        "correcta": "Rebelarse contra las tradiciones clínicas no empíricas (como el psicoanálisis) enfocándose en principios de condicionamiento y cambio directo de conducta.",
        "explicacion": "La primera ola fue una rebelión contra conceptos clínicos vagos, basándose en principios de aprendizaje científicamente establecidos y dirigidos al cambio de primer orden."
    },
    {
        "pregunta": "¿Qué característica fundamental distingue a la 'segunda ola' (Terapia Cognitiva) de la primera?",
        "opciones": [
            "El abandono total de los métodos conductuales.",
            "La incorporación de la cognición como objetivo central, buscando detectar y corregir pensamientos irracionales o defectuosos.",
            "El énfasis en el contexto histórico y los valores del paciente.",
            "La idea de que intentar controlar los pensamientos es contraproducente."
        ],
        "correcta": "La incorporación de la cognición como objetivo central, buscando detectar y corregir pensamientos irracionales o defectuosos.",
        "explicacion": "La segunda ola mantuvo el enfoque de cambio directo pero incorporó principios cognitivos, tratando los pensamientos irracionales mediante su detección, disputa y corrección."
    },
    {
        "pregunta": "¿Qué anomalía empírica contribuyó al surgimiento de la 'tercera ola'?",
        "opciones": [
            "Se descubrió que el condicionamiento clásico no funcionaba en humanos.",
            "Estudios mostraron que las intervenciones cognitivas no siempre añadían beneficios adicionales a las intervenciones puramente conductuales en el tratamiento de la depresión.",
            "La medicación demostró ser superior a cualquier forma de terapia hablada.",
            "Los pacientes rechazaban masivamente las técnicas de relajación."
        ],
        "correcta": "Estudios mostraron que las intervenciones cognitivas no siempre añadían beneficios adicionales a las intervenciones puramente conductuales en el tratamiento de la depresión.",
        "explicacion": "Hayes cita estudios de análisis de componentes que cuestionaron si el cambio cognitivo directo era necesario para la mejora clínica."
    },
    {
        "pregunta": "Filosóficamente, ¿cuál es la base de la tercera ola?",
        "opciones": [
            "Pasa de una visión mecanicista a una visión de Contextualismo Funcional.",
            "Pasa del empirismo al misticismo religioso.",
            "Pasa de centrarse en el individuo a centrarse exclusivamente en la sociedad.",
            "Vuelve a adoptar el modelo psicoanalítico de Freud."
        ],
        "correcta": "Pasa de una visión mecanicista a una visión de Contextualismo Funcional.",
        "explicacion": "La tercera ola se basa en el contextualismo funcional, enfocado en el acto en contexto y la utilidad pragmática."
    },
    {
        "pregunta": "¿Cuál es el objetivo principal de las terapias de tercera ola como ACT?",
        "opciones": [
            "Lograr la relajación total del sistema nervioso.",
            "Eliminar por completo los pensamientos negativos para ser feliz.",
            "Construir repertorios flexibles y efectivos enfocados en la función de los eventos más que en su forma.",
            "Convencer al paciente de que sus creencias son lógicamente falsas."
        ],
        "correcta": "Construir repertorios flexibles y efectivos enfocados en la función de los eventos más que en su forma.",
        "explicacion": "Se busca el cambio contextual y funcional más que simplemente eliminar síntomas."
    },
    {
        "pregunta": "¿Qué terapias se consideran ejemplos representativos de esta 'tercera ola'?",
        "opciones": [
            "Psicoanálisis y Terapia Gestalt.",
            "Terapia de Aceptación y Compromiso (ACT), Terapia Dialéctico Conductual (DBT) y Psicoterapia Analítica Funcional (FAP).",
            "Desensibilización Sistemática y Terapia Racional Emotiva Conductual (TREC).",
            "Hipnosis y Programación Neurolingüística (PNL)."
        ],
        "correcta": "Terapia de Aceptación y Compromiso (ACT), Terapia Dialéctico Conductual (DBT) y Psicoterapia Analítica Funcional (FAP).",
        "explicacion": "El artículo enumera a ACT, DBT, FAP y MBCT como intervenciones de la tercera ola."
    },
    {
        "pregunta": "¿Por qué la evitación experiencial suele fallar en humanos según la Teoría de los Marcos Relacionales?",
        "opciones": [
            "Porque los humanos no tienen suficiente fuerza de voluntad.",
            "Porque el lenguaje permite que el dolor psicológico aparezca en cualquier situación a través de claves arbitrarias.",
            "Porque los humanos están biológicamente programados para sufrir más que los animales.",
            "Porque la evitación solo funciona si se toman medicamentos."
        ],
        "correcta": "Porque el lenguaje permite que el dolor psicológico aparezca en cualquier situación a través de claves arbitrarias.",
        "explicacion": "Los marcos relacionales hacen que evitar pensamientos no sea efectivo."
    },
    {
        "pregunta": "¿Qué haría un terapeuta de tercera ola si un paciente piensa 'soy únúil'?",
        "opciones": [
            "Estaría de acuerdo con el paciente para validar su sufrimiento.",
            "Buscaría el trauma infantil que originó esa idea.",
            "Alteraría la función del pensamiento mediante la 'defusión'.",
            "Enseñaría al paciente a repetir 'soy útil' hasta creerlo."
        ],
        "correcta": "Alteraría la función del pensamiento mediante la 'defusión'.",
        "explicacion": "Se cambia la relación con el pensamiento en lugar de debatir su veracidad."
    },
    {
        "pregunta": "¿Qué metáfora utiliza Hayes para explicar el fracaso del control en el sufrimiento humano?",
        "opciones": [
            "La metáfora de la computadora defectuosa.",
            "La metáfora del 'hombre en el hoyo'.",
            "La metáfora del vaso medio lleno.",
            "La metáfora del perro de Pavlov."
        ],
        "correcta": "La metáfora del 'hombre en el hoyo'.",
        "explicacion": "Ilustra cómo las herramientas de control pueden empeorar el problema."
    },
    {
        "pregunta": "¿Cuál es el papel de los 'Valores' en la tercera ola?",
        "opciones": [
            "Son reglas morales estrictas que el paciente debe seguir.",
            "Son irrelevantes, lo importante es reducir la ansiedad.",
            "Son cualidades de acción elegidas que dignifican el sufrimiento y guían la construcción de una vida vital.",
            "Son metas concretas que deben lograrse para finalizar la terapia."
        ],
        "correcta": "Son cualidades de acción elegidas que dignifican el sufrimiento y guían la construcción de una vida vital.",
        "explicacion": "Los valores guían el cambio y dan sentido al malestar aceptado."
    }
]

# -------------------- Estado --------------------
if "indice" not in st.session_state:
    st.session_state.indice = 0
    st.session_state.puntaje = 0
    st.session_state.mostrar_feedback = False
    st.session_state.seleccion = ""

# -------------------- UI --------------------
st.title("🧠 Trivia: Las Tres Olas de la Terapia Conductual")
st.write("Responde las siguientes preguntas basadas en el artículo de Hayes. Recibirás feedback inmediato.")

if st.session_state.indice < len(cuestionario):
    pregunta = cuestionario[st.session_state.indice]
    st.subheader(f"Pregunta {st.session_state.indice + 1}")
    st.write(pregunta["pregunta"])

    seleccion = st.radio("Opciones:", pregunta["opciones"], index=None, key=f"pregunta_{st.session_state.indice}")

    if st.button("Responder"):
        st.session_state.seleccion = seleccion
        st.session_state.mostrar_feedback = True
        if seleccion == pregunta["correcta"]:
            st.session_state.puntaje += 1

    if st.session_state.mostrar_feedback:
        if st.session_state.seleccion == pregunta["correcta"]:
            st.success("✅ Correcto")
        else:
            st.error("❌ Incorrecto")
            st.info(f"ℹ️ Explicación: {pregunta['explicacion']}")

        if st.button("Siguiente"):
            st.session_state.indice += 1
            st.session_state.mostrar_feedback = False
            st.session_state.seleccion = ""
else:
    st.success(f"🎉 ¡Trivia finalizada! Tu puntaje final es {st.session_state.puntaje} de {len(cuestionario)}.")
    if st.button("Reiniciar"):
        st.session_state.indice = 0
        st.session_state.puntaje = 0
        st.session_state.mostrar_feedback = False
        st.session_state.seleccion = ""
