import streamlit as st

st.title("Segundo ejercicio del dia!")

valor = st.slider("Selecciona un valor", 0, 100, 25)
st.write(f"El valor seleccionado es:",valor)