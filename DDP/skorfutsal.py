
import pandas as pd
import streamlit as st

st.title("Dashboard Skor Futsal Kelas ⚽")

# Membaca data CSV
df = pd.read_csv("data_futsal_kelas.csv", skipinitialspace=True)
# Filter berdasarkan kelas
kelas = st.sidebar.selectbox(
    "Pilih Kelas",
    df["kelas"].unique()
)

data = df[df["kelas"] == kelas]

# Menampilkan statistik
kol1, kol2 = st.columns(2)

kol1.metric("Jumlah Pertandingan", len(data))

rata = round(data["skor"].mean(), 1)
kol2.metric("Rata-rata Skor", rata)

# Membuat tab
tab1, tab2 = st.tabs(["Tabel Skor", "Grafik Skor"])

with tab1:
    st.dataframe(data)

with tab2:
    st.bar_chart(data, x="lawan", y="skor")
