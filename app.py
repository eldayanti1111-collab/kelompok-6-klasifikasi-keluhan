
import streamlit as st
from core import AnalisisError, analisis_tiket

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Sistem Klasifikasi Keluhan",
    page_icon="🏫",
    layout="centered"
)

# ==========================================
# SESSION STATE
# ==========================================

if "sedang_memproses" not in st.session_state:
    st.session_state["sedang_memproses"] = False

if "hasil_analisis" not in st.session_state:
    st.session_state["hasil_analisis"] = None


# ==========================================
# JUDUL APLIKASI
# ==========================================

st.title("Sistem Klasifikasi Keluhan")
st.caption("Fasilitas Umum / Ruang Bersama")

st.write(
    "Masukkan keluhan mengenai fasilitas umum "
    "untuk mendapatkan hasil analisis otomatis."
)


# ==========================================
# SIDEBAR PETUNJUK
# ==========================================

with st.sidebar:
    st.header("Petunjuk Penggunaan")

    st.markdown(
        """
        1. Masukkan satu keluhan.
        2. Klik tombol Analisis Laporan.
        3. Periksa hasil analisis.

        **Catatan:**
        Hasil AI perlu diverifikasi oleh petugas,
        terutama untuk kasus darurat.
        """
    )

    if st.button(
        "Isi Contoh Keluhan",
        disabled=st.session_state["sedang_memproses"]
    ):
        st.session_state["keluhan_input"] = (
            "Ada kabel listrik terkelupas dan "
            "mengeluarkan percikan api di ruang "
            "laboratorium komputer Gedung B."
        )

        st.session_state["hasil_analisis"] = None
        st.rerun()


# ==========================================
# AREA INPUT KELUHAN
# ==========================================

keluhan = st.text_area(
    "Masukkan Keluhan",
    height=150,
    placeholder="Contoh: Lampu ruang kelas rusak...",
    key="keluhan_input",
    disabled=st.session_state["sedang_memproses"]
)


# ==========================================
# TOMBOL ANALISIS
# ==========================================

analisis = st.button(
    "Analisis Laporan",
    type="primary",
    disabled=st.session_state["sedang_memproses"]
)

if analisis:

    # Hapus hasil sebelumnya agar tidak menampilkan
    # hasil lama ketika analisis terbaru gagal.
    st.session_state["hasil_analisis"] = None

    # S1: Validasi input kosong
    if not keluhan or not keluhan.strip():

        st.warning(
            "Masukan tidak boleh kosong. "
            "Silakan isi teks terlebih dahulu."
        )

    # S2: Validasi panjang teks
    elif len(keluhan.strip()) > 2000:

        st.warning(
            "Teks terlalu panjang. "
            "Ringkas maksimal 2000 karakter."
        )

    else:

        st.session_state["sedang_memproses"] = True

        try:
            with st.spinner(
                "Sedang menganalisis keluhan... Mohon tunggu."
            ):

                hasil = analisis_tiket(keluhan.strip())

                st.session_state["hasil_analisis"] = hasil

        # Menangkap kesalahan yang sudah dikendalikan core.py
        except AnalisisError as err:

            st.error(str(err))

        # Menangkap kesalahan tidak terduga
        except Exception:

            st.error(
                "Terjadi kendala tak terduga pada sistem. "
                "Silakan coba beberapa saat lagi."
            )

        finally:

            st.session_state["sedang_memproses"] = False


# ==========================================
# MENAMPILKAN HASIL ANALISIS
# ==========================================

if st.session_state["hasil_analisis"] is not None:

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

    # ======================================
    # PENGINGAT HUMAN-IN-THE-LOOP
    # ======================================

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

    # ======================================
    # DATA TEKNIS JSON
    # ======================================

    with st.expander("Lihat Data Teknis (JSON)"):

        st.json(hasil)
