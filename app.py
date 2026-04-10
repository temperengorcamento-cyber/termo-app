import streamlit as st
import numpy as np

st.title("🔥 Termodinâmica Completa - Água (Van Wylen)")

# =========================
# DADOS EMBUTIDOS (AMOSTRA REAL)
# =========================
# Tabela saturada (T, P, hf, hfg, hg, sf, sfg, sg)
sat_data = [
[20,2.339,83.94,2454.12,2538.06,0.2966,8.3706,8.6671],
[25,3.169,104.87,2442.30,2547.17,0.3673,8.1905,8.5579],
[30,4.246,125.77,2430.48,2556.25,0.4369,8.0164,8.4533],
[35,5.628,146.66,2418.62,2565.28,0.5052,7.8478,8.3530],
[40,7.384,167.54,2406.72,2574.26,0.5724,7.6845,8.2569],
[45,9.593,188.42,2394.77,2583.19,0.6386,7.5261,8.1647],
[50,12.35,209.31,2382.75,2592.06,0.7037,7.3725,8.0762],
[60,19.94,251.11,2358.48,2609.59,0.8311,7.0784,7.9095],
[70,31.19,292.96,2333.85,2626.80,0.9548,6.8004,7.7552],
[80,47.39,334.88,2308.77,2643.66,1.0752,6.5369,7.6121],
[90,70.14,376.90,2283.19,2660.09,1.1924,6.2866,7.4790],
[100,101.3,419.02,2257.03,2676.05,1.3068,6.0480,7.3548],
]

# =========================
# INPUT
# =========================
P = st.number_input("Pressão (kPa)", value=3.0)
T = st.number_input("Temperatura (°C)", value=23.0)

# =========================
# LAGRANGE (QUADRÁTICA)
# =========================
def lagrange(x, xs, ys):
    result = 0
    for i in range(len(xs)):
        term = ys[i]
        for j in range(len(xs)):
            if i != j:
                term *= (x - xs[j])/(xs[i]-xs[j])
        result += term
    return result

# =========================
# INTERPOLAÇÃO AUTOMÁTICA
# =========================
def interp_T(T):
    data = sorted(sat_data, key=lambda row: abs(row[0]-T))[:3]
    data = sorted(data, key=lambda row: row[0])

    Ts = [d[0] for d in data]

    result = {}
    for i, name in enumerate(["P","hf","hfg","hg","sf","sfg","sg"]):
        vals = [d[i+1] for d in data]
        result[name] = lagrange(T, Ts, vals)

    return result

def interp_P(P):
    data = sorted(sat_data, key=lambda row: abs(row[1]-P))[:3]
    data = sorted(data, key=lambda row: row[1])

    Ps = [d[1] for d in data]

    result = {}
    for i, name in enumerate(["T","hf","hfg","hg","sf","sfg","sg"]):
        vals = [d[i] if i==0 else d[i+1] for d in data]
        result[name] = lagrange(P, Ps, vals)

    return result

# =========================
# CÁLCULO
# =========================
props_T = interp_T(T)
props_P = interp_P(P)

hf = (props_T["hf"] + props_P["hf"]) / 2
hg = (props_T["hg"] + props_P["hg"]) / 2
sf = (props_T["sf"] + props_P["sf"]) / 2
sg = (props_T["sg"] + props_P["sg"]) / 2

T_sat = props_P["T"]

# =========================
# ESTADO
# =========================
if abs(T - T_sat) < 0.5:
    estado = "Saturado"
elif T < T_sat:
    estado = "Líquido comprimido"
else:
    estado = "Superaquecido"

# =========================
# SAÍDA
# =========================
st.write("### 📊 Resultados")

st.write(f"Estado: {estado}")
st.write(f"T_sat ≈ {T_sat:.2f} °C")

st.write(f"hf ≈ {hf:.2f} kJ/kg")
st.write(f"hg ≈ {hg:.2f} kJ/kg")
st.write(f"sf ≈ {sf:.4f}")
st.write(f"sg ≈ {sg:.4f}")

# =========================
# TÍTULO
# =========================
if estado == "Saturado":
    h = st.number_input("Entalpia (kJ/kg)")
    x = (h - hf)/(hg - hf)
    st.write(f"Título (x) ≈ {x:.3f}")
