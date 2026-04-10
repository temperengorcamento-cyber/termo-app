import streamlit as st

st.title("Calculadora Termodinâmica - Van Wylen")

P = st.number_input("Pressão (kPa)")
T = st.number_input("Temperatura (°C)")

st.write("### Interpolação Quadrática")

x = st.number_input("x")
x1 = st.number_input("x1")
x2 = st.number_input("x2")
x3 = st.number_input("x3")

f1 = st.number_input("f1")
f2 = st.number_input("f2")
f3 = st.number_input("f3")

def lagrange(x, x1, x2, x3, f1, f2, f3):
    L1 = ((x-x2)*(x-x3))/((x1-x2)*(x1-x3))
    L2 = ((x-x1)*(x-x3))/((x2-x1)*(x2-x3))
    L3 = ((x-x1)*(x-x2))/((x3-x1)*(x3-x2))
    return f1*L1 + f2*L2 + f3*L3

resultado = lagrange(x, x1, x2, x3, f1, f2, f3)

st.write("Resultado:", resultado)
