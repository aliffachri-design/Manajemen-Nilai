import streamlit as st
import requests

SERVER_URL = "http://127.0.0.1:5000"

st.title("🎓 Manajemen Nilai Mahasiswa")

menu = st.sidebar.selectbox(
    "Menu",
    ["Tambah Mahasiswa", "Tambah Nilai", "Lihat Data Mahasiswa"]
)

# =====================
# TAMBAH MAHASISWA
# =====================
if menu == "Tambah Mahasiswa":
    st.header("Tambah Mahasiswa")

    nim = st.text_input("NIM")
    nama = st.text_input("Nama")

    if st.button("Simpan"):
        response = requests.post(
            f"{SERVER_URL}/mahasiswa",
            json={"nim": nim, "nama": nama}
        )
        st.success(response.json()["message"])


# =====================
# TAMBAH NILAI
# =====================
elif menu == "Tambah Nilai":
    st.header("Tambah Nilai Mahasiswa")

    nim = st.text_input("NIM Mahasiswa")
    nilai = st.number_input("Nilai", 0, 100)

    if st.button("Tambah Nilai"):
        response = requests.post(
            f"{SERVER_URL}/nilai/{nim}",
            json={"nilai": nilai}
        )

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error("Mahasiswa tidak ditemukan")


# =====================
# LIHAT DATA
# =====================
elif menu == "Lihat Data Mahasiswa":
    st.header("Data Mahasiswa")

    response = requests.get(f"{SERVER_URL}/mahasiswa")
    data = response.json()

    if len(data) == 0:
        st.info("Belum ada data mahasiswa")
    else:
        st.table(data)
