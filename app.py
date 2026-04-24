import streamlit as st
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# SIMULASI DES
# ===============================
def simulasi(N, min_time, max_time, seed):
    random.seed(seed)

    current_time = 0
    pelayanan = []
    mulai = []
    selesai = []
    tunggu = []

    for i in range(N):
        service_time = random.uniform(min_time, max_time)

        start = current_time
        finish = start + service_time

        mulai.append(start)
        selesai.append(finish)
        pelayanan.append(service_time)
        tunggu.append(start)

        current_time = finish

    total = current_time
    avg_wait = np.mean(tunggu)
    util = sum(pelayanan) / total

    return total, avg_wait, util, pelayanan, mulai, selesai


# ===============================
# UI HEADER
# ===============================
st.set_page_config(page_title="Simulasi Ujian", layout="wide")

st.markdown("""
# 📘 Simulasi Pembagian Lembar Jawaban
### Discrete Event Simulation (Single Server - FIFO)

Simulasi untuk menghitung waktu pembagian lembar ujian mahasiswa.
""")

# ===============================
# SIDEBAR
# ===============================
st.sidebar.header("⚙️ Konfigurasi")

N = st.sidebar.slider("Jumlah Mahasiswa", 1, 100, 30)
min_time = st.sidebar.number_input("Waktu Minimum (menit)", 1.0, 10.0, 1.0)
max_time = st.sidebar.number_input("Waktu Maksimum (menit)", 1.0, 10.0, 3.0)
seed = st.sidebar.number_input("Random Seed", value=42)

run = st.sidebar.button("▶ Jalankan Simulasi")

# ===============================
# SIMULASI
# ===============================
if run:
    total, avg_wait, util, pelayanan, mulai, selesai = simulasi(
        N, min_time, max_time, seed
    )

    # ===========================
    # KPI (mirip dashboard)
    # ===========================
    st.subheader("📊 Statistik Utama")

    col1, col2, col3 = st.columns(3)

    col1.metric("⏱ Total Waktu", f"{total:.2f} menit")
    col2.metric("⌛ Rata-rata Tunggu", f"{avg_wait:.2f} menit")
    col3.metric("📈 Utilisasi", f"{util*100:.2f}%")

    # ===========================
    # TABS (mirip file kamu)
    # ===========================
    tab1, tab2, tab3 = st.tabs(["Distribusi", "Event Tracing", "Analisis"])

    # ===========================
    # TAB 1 - DISTRIBUSI
    # ===========================
    with tab1:
        st.subheader("Distribusi Waktu Pelayanan")

        fig, ax = plt.subplots()
        ax.hist(pelayanan)
        ax.set_title("Histogram Waktu Pelayanan")
        st.pyplot(fig)

    # ===========================
    # TAB 2 - EVENT TRACING
    # ===========================
    with tab2:
        st.subheader("Event Tracing")

        df = pd.DataFrame({
            "Mahasiswa": range(1, N+1),
            "Mulai": mulai,
            "Selesai": selesai,
            "Durasi": pelayanan
        })

        st.dataframe(df, use_container_width=True)

    # ===========================
    # TAB 3 - ANALISIS
    # ===========================
    with tab3:
        st.subheader("Analisis Sistem")

        st.write(f"""
        - Total waktu meningkat jika jumlah mahasiswa bertambah  
        - Tidak ada idle time (utilisasi tinggi)  
        - Mahasiswa terakhir memiliki waktu tunggu paling besar  
        """)

else:
    st.info("Klik **Jalankan Simulasi** di sidebar untuk memulai 🚀")