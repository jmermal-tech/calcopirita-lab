
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(
    page_title="CALCOPIRITA LAB",
    page_icon="🧪",
    layout="wide"
)

# DISEÑO
st.markdown("""
<style>
.stApp {background-color: #F4F7FB;}
section[data-testid="stSidebar"] {
    background-color: #E8EEF5;
}
h1, h2, h3 {color: #17365D;}
div.stButton > button {
    background-color: #17365D;
    color: white;
    border-radius: 8px;
    border: none;
    height: 45px;
    font-weight: bold;
}
div.stButton > button:hover {
    background-color: #245B8F;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# MODELO MATEMATICO
def f(x, k, t):
    return 1 - (1-x)**(1/3) - k*t

def df(x):
    return (1/3)*(1-x)**(-2/3)

# BISECCION
def biseccion(k, t):
    a, b = 0.0, 1.0

    for i in range(1, 1001):
        x = (a+b)/2

        if abs(f(x,k,t)) < 1e-10:
            return x, i

        if f(a,k,t)*f(x,k,t) < 0:
            b = x
        else:
            a = x

    return (a+b)/2, 1000

# NEWTON-RAPHSON PROTEGIDO
def newton(k, t):
    a, b = 0.0, 1.0
    x = 0.5

    for i in range(1, 1001):
        fx = f(x,k,t)

        if abs(fx) < 1e-10:
            return x, i

        if fx < 0:
            a = x
        else:
            b = x

        xn = x - fx/df(x)

        if not (a < xn < b):
            xn = (a+b)/2

        if abs(xn-x) < 1e-10:
            return xn, i

        x = xn

    return x, 1000

# ENCABEZADO
st.markdown("""
# 🧪 CALCOPIRITA LAB
### SOFTWARE DE ANÁLISIS NUMÉRICO DE LIXIVIACIÓN

Herramienta computacional para el cálculo de la
fracción reaccionada de calcopirita mediante
métodos numéricos.
""")

st.divider()

# PANEL DE DATOS
st.sidebar.header("PARÁMETROS DEL EXPERIMENTO")
st.sidebar.write("Ingrese las condiciones de evaluación.")

temperatura = st.sidebar.selectbox(
    "Temperatura (°C)", [10, 20, 30]
)

constantes = {
    10: 0.0029,
    20: 0.0049,
    30: 0.0190
}

k = constantes[temperatura]

st.sidebar.info(f"Constante cinética: {k} h⁻¹")

tiempo = st.sidebar.number_input(
    "Tiempo de reacción (horas)",
    min_value=0.01,
    value=2.0,
    step=1.0
)

calcular = st.sidebar.button(
    "CALCULAR RESULTADOS",
    use_container_width=True
)

st.sidebar.divider()
st.sidebar.caption("CALCOPIRITA LAB | Investigación académica")

# INFORMACION DEL MODELO
with st.expander("Fundamento matemático del modelo"):
    st.latex(r"1-(1-X)^{1/3}=kt")
    st.write("Donde:")
    st.write("- X: fracción reaccionada.")
    st.write("- k: constante cinética (h⁻¹).")
    st.write("- t: tiempo de reacción (h).")
    st.write("Métodos utilizados: Bisección y Newton-Raphson.")

# RESULTADOS
if calcular:

    if k*tiempo >= 1:
        st.error("El tiempo ingresado está fuera del dominio del modelo.")
    else:
        xb, ib = biseccion(k, tiempo)
        xn, inn = newton(k, tiempo)

        st.subheader("Resultados del cálculo")

        c1, c2, c3 = st.columns(3)

        c1.metric("Temperatura", f"{temperatura} °C")
        c2.metric("Tiempo", f"{tiempo:.2f} h")
        c3.metric("Constante cinética", f"{k} h⁻¹")

        st.divider()

        r1, r2 = st.columns(2)

        r1.metric(
            "Método de Bisección",
            f"{xb*100:.6f} %"
        )

        r2.metric(
            "Método Newton-Raphson",
            f"{xn*100:.6f} %"
        )

        st.subheader("Comparación de métodos")

        tabla = pd.DataFrame({
            "Método": ["Bisección", "Newton-Raphson"],
            "Fracción reaccionada (%)": [
                xb*100, xn*100
            ],
            "Iteraciones": [ib, inn]
        })

        st.dataframe(
            tabla.round(8),
            use_container_width=True,
            hide_index=True
        )

        st.write(
            f"Diferencia entre métodos: "
            f"{abs(xb-xn)*100:.10f} puntos porcentuales"
        )

        st.divider()

        # GRAFICA
        st.subheader("Cinética de lixiviación")

        fig, ax = plt.subplots(figsize=(10, 5))

        tiempos = np.linspace(0, 50, 101)

        for temp, constante in constantes.items():
            valores = [
                (1-(1-constante*t)**3)*100
                for t in tiempos
            ]

            ax.plot(
                tiempos,
                valores,
                linewidth=2,
                label=f"{temp} °C"
            )

        ax.set_xlabel("Tiempo de reacción (horas)")
        ax.set_ylabel("Fracción reaccionada (%)")
        ax.set_title("Evolución de la fracción reaccionada")
        ax.legend(title="Temperatura")
        ax.grid(alpha=0.25)

        st.pyplot(fig)

        st.success("Cálculo finalizado correctamente.")

else:
    st.info(
        "Seleccione la temperatura y el tiempo en el "
        "panel izquierdo. Luego presione CALCULAR RESULTADOS."
    )

    st.subheader("Descripción del software")

    a, b = st.columns(2)

    with a:
        st.markdown("#### Métodos numéricos")
        st.write("• Método de Bisección")
        st.write("• Método de Newton-Raphson protegido")

    with b:
        st.markdown("#### Análisis cinético")
        st.write("• Evaluación de temperaturas")
        st.write("• Cálculo de fracción reaccionada")
        st.write("• Representación gráfica")
