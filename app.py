
import streamlit as st
from core import analisis_tiket

# Konfigurasi halaman
st.set_page_config(
    page_title="Sistem Klasifikasi Keluhan",
    page_icon="🏫",
    layout="centered"
)

# Judul aplikasi
st.title("Sistem Klasifikasi Keluhan")
st.caption("Fasilitas Umum / Ruang Bersama")

st.write(
    "Masukkan keluhan mengenai fasilitas umum "
    "untuk mendapatkan hasil analisis otomatis."
)

# Petunjuk penggunaan
with st.sidebar:
    st.header("Petunjuk Penggunaan")
    st.markdown(
        """
        1. Masukkan satu keluhan.
        2. Klik tombol Analisis Laporan.
        3. Periksa hasil analisis.
        
        **Catatan:** Hasil AI perlu diverifikasi
        oleh petugas, terutama untuk kasus darurat.
        """
    )

    if st.button("Isi Contoh Keluhan"):
        st.session_state["keluhan_input"] = (
            "Ada kabel listrik terkelupas dan "
            "mengeluarkan percikan api di ruang "
            "laboratorium komputer Gedung B."
        )
        st.session_state.pop("hasil_analisis", None)

# Area input
keluhan = st.text_area(
    "Masukkan Keluhan",
    height=150,
    placeholder="Contoh: Lampu ruang kelas rusak...",
    key="keluhan_input"
)

# Tombol analisis
if st.button("Analisis Laporan", type="primary"):
    if not keluhan.strip():
        st.warning(
            "Keluhan tidak boleh kosong. "
            "Silakan masukkan keluhan terlebih dahulu."
        )
    else:
        with st.spinner("Sedang menganalisis keluhan..."):
            try:
                hasil = analisis_tiket(keluhan.strip())

                if not isinstance(hasil, dict):
                    raise ValueError("Hasil analisis tidak valid.")

                st.session_state["hasil_analisis"] = hasil

            except Exception:
                st.error(
                    "Analisis gagal. Periksa koneksi internet "
                    "dan konfigurasi API, lalu coba lagi."
                )

# Menampilkan hasil
if "hasil_analisis" in st.session_state:
    hasil = st.session_state["hasil_analisis"]

    st.divider()
    st.subheader("Hasil Analisis Keluhan")

    kolom1, kolom2 = st.columns(2)
    kolom3, kolom4 = st.columns(2)

    kolom1.metric(
        "Jenis Fasilitas",
        hasil.get("jenis_fasilitas", "-")
    )

    kolom2.metric(
        "Lokasi",
        hasil.get("lokasi", "-")
    )

    kolom3.metric(
        "Tingkat Urgensi",
        hasil.get("tingkat_urgensi", "-")
    )

    kolom4.metric(
        "Indikasi Keselamatan",
        hasil.get("indikasi_keselamatan", "-")
    )

    urgensi = str(
        hasil.get("tingkat_urgensi", "")
    ).strip().lower()

    keselamatan = str(
        hasil.get("indikasi_keselamatan", "")
    ).strip().lower()

    if urgensi in ["tinggi", "kritis"] or (
        keselamatan and keselamatan != "tidak ada"
    ):
        st.warning(
            "Perhatian: Laporan ini memerlukan "
            "pemeriksaan dan konfirmasi petugas."
        )
    else:
        st.info(
            "Silakan periksa kembali hasil analisis "
            "sebelum menentukan tindak lanjut."
        )

    with st.expander("Lihat Data Teknis (JSON)"):
        st.json(hasil)
