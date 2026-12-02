
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="CALCOPIRITA LAB", page_icon="🧪")

def f(x, k, t):
    return 1 - (1-x)**(1/3) - k*t

def df(x):
    return (1/3)*(1-x)**(-2/3)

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

st.title("🧪 CALCOPIRITA LAB")
st.subheader("Cálculo numérico de la lixiviación de calcopirita")

st.write("Ingrese las condiciones del experimento.")

temp = st.selectbox("Temperatura", [10, 20, 30])

constantes = {10: 0.0029, 20: 0.0049, 30: 0.0190}
k = constantes[temp]

st.write(f"Constante cinética: {k} h⁻¹")

tiempo = st.number_input(
    "Tiempo de reacción (horas)",
    min_value=0.01,
    value=2.0
)

if st.button("CALCULAR", type="primary"):

    if k*tiempo >= 1:
        st.error("El tiempo supera el límite del modelo.")
    else:
        xb, ib = biseccion(k, tiempo)
        xn, inn = newton(k, tiempo)

        st.success("Cálculo realizado correctamente")

        col1, col2 = st.columns(2)

        col1.metric("Bisección", f"{xb*100:.6f}%")
        col2.metric("Newton-Raphson", f"{xn*100:.6f}%")

        st.write("### Comparación de métodos")

        tabla = pd.DataFrame({
            "Método": ["Bisección", "Newton-Raphson"],
            "Fracción (%)": [xb*100, xn*100],
            "Iteraciones": [ib, inn]
        })

        st.dataframe(tabla, hide_index=True)

        st.write("### Gráfica de lixiviación")

        tiempos = list(range(51))
        fig, ax = plt.subplots()

        for temperatura, constante in constantes.items():
            valores = [
                (1-(1-constante*t)**3)*100
                for t in tiempos
            ]
            ax.plot(tiempos, valores, label=f"{temperatura} °C")

        ax.set_xlabel("Tiempo (horas)")
        ax.set_ylabel("Fracción reaccionada (%)")
        ax.set_title("Cinética de lixiviación de calcopirita")
        ax.legend()
        ax.grid(alpha=0.3)

        st.pyplot(fig)
