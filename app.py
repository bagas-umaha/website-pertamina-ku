import streamlit as st
import pandas as pd

# Membuat judul website
st.title("Data MyPertamina")

# Membaca file CSV
data = pd.read_csv("MyPertamina1.csv")

# Menampilkan data dalam bentuk tabel di website
st.write("Berikut adalah tampilan datanya:")
st.dataframe(data)