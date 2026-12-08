import streamlit as st
import pandas as pd
from scipy.optimize import linprog
from modules.database import DatabaseKurikulum
from modules.visualizer import VisualisasiAkademik

st.set_page_config(
    page_title="Strategi SKS & Analisis Akademik",
    page_icon="🎓",
    layout="wide"
)

BOBOT_NILAI = {
    "A": 4.0,
    "AB": 3.5,
    "B": 3.0,
    "BC": 2.5,
    "C": 2.0,
    "D": 1.0,
    "E": 0.0
}

if "sudah_masuk" not in st.session_state:
    st.session_state.sudah_masuk = False
if "profil" not in st.session_state:
    st.session_state.profil = {"nama": "", "nim": "", "prodi": "Teknik Geofisika"}
if "daftar_nilai" not in st.session_state:
    st.session_state.daftar_nilai = []

db = DatabaseKurikulum()
df_kurikulum = db.ambil_semua_matkul()
vis = VisualisasiAkademik()

def hitung_strategi_sks(sks_sekarang, poin_sekarang, sks_rencana, target_ipk):
    if sks_rencana <= 0:
        return {"status": "lulus"}

    total_sks_target = sks_sekarang + sks_rencana
    poin_dibutuhkan = (target_ipk * total_sks_target) - poin_sekarang

    c = [5, 4, 3, 2, 1]
    A_ub = [[-4.0, -3.5, -3.0, -2.5, -2.0]]
    b_ub = [-poin_dibutuhkan]
    A_eq = [[1, 1, 1, 1, 1]]
    b_eq = [sks_rencana]
    bounds = [(0, sks_rencana) for _ in range(5)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")

    if res.success:
        hasil = [round(val) for val in res.x]
        selisih = sks_rencana - sum(hasil)
        if selisih != 0:
            idx_max = hasil.index(max(hasil))
            hasil[idx_max] = max(0, hasil[idx_max] + selisih)
        return {
            "status": "optimal",
            "A": hasil[0],
            "AB": hasil[1],
            "B": hasil[2],
            "BC": hasil[3],
            "C": hasil[4],
        }
    else:
        return {"status": "tidak_tercapai"}

# ==============================================================================
# HALAMAN 1: FORM PROFIL AWAL
# ==============================================================================
if not st.session_state.sudah_masuk:
    st.markdown("<br>", unsafe_allow_html=True)
    col_kiri, col_tengah, col_kanan = st.columns([1, 1.6, 1])

    with col_tengah:
        st.title("🎓 Analisis Akademik & Strategi SKS")
        st.write("Lengkapi data diri terlebih dahulu sebelum masuk ke dashboard.")

        with st.form("form_masuk"):
            nama_input = st.text_input("Nama Lengkap", placeholder="Contoh: Jihan")
            nim_input = st.text_input("NIM", placeholder="Contoh: 125120134")
            prodi_input = st.selectbox(
                "Program Studi",
                options=["Teknik Geofisika", "Program Studi Lainnya"]
            )

            st.caption("💡 Memilih **Teknik Geofisika** akan menampilkan seluruh daftar mata kuliah TG secara otomatis. Memilih **Program Studi Lainnya** akan membuka input mata kuliah mandiri.")

            tombol_masuk = st.form_submit_button("Masuk ke Dashboard 🚀", use_container_width=True, type="primary")

            if tombol_masuk:
                if not nama_input.strip() or not nim_input.strip():
                    st.error("Nama dan NIM wajib diisi terlebih dahulu.")
                else:
                    st.session_state.profil = {
                        "nama": nama_input.strip(),
                        "nim": nim_input.strip(),
                        "prodi": prodi_input
                    }
                    st.session_state.sudah_masuk = True
                    st.rerun()

# ==============================================================================
# HALAMAN 2: DASHBOARD UTAMA
# ==============================================================================
else:
    profil = st.session_state.profil

    with st.sidebar:
        st.header("🎓 Profil Mahasiswa")
        st.info(f"**{profil['nama']}**\n\nNIM: `{profil['nim']}`\n\nProdi: **{profil['prodi']}**")

        if st.button("✏️ Ubah Profil / Ganti Prodi", use_container_width=True):
            st.session_state.sudah_masuk = False
            st.rerun()

        st.divider()
        st.subheader("🎯 Target Kelulusan")
        total_sks_lulus = st.number_input("Total SKS Syarat Lulus", min_value=120, max_value=160, value=144)
        target_ipk = st.slider("Target IPK Akhir", min_value=2.50, max_value=4.00, value=3.75, step=0.01)

        st.divider()
        mode_simulasi = st.radio(
            "Mode Simulasi SKS:",
            ["Seluruh Sisa SKS Menuju Lulus", "Rencana SKS Semester Depan"]
        )

        sks_semester_depan = 20
        if mode_simulasi == "Rencana SKS Semester Depan":
            sks_semester_depan = st.number_input("Rencana Ambil SKS Semester Depan", min_value=1, max_value=24, value=20)

        st.divider()
        if st.button("🗑️ Reset Semua Data Nilai", use_container_width=True):
            st.session_state.daftar_nilai = []
            st.rerun()

    st.title("📊 Dashboard Performa & Strategi SKS")

    df_nilai = pd.DataFrame(st.session_state.daftar_nilai)

    if not df_nilai.empty:
        sks_ditempuh = int(df_nilai["SKS"].sum())
        poin_total = float((df_nilai["SKS"] * df_nilai["Bobot"]).sum())
        ipk_sekarang = poin_total / sks_ditempuh if sks_ditempuh > 0 else 0.0
    else:
        sks_ditempuh = 0
        poin_total = 0.0
        ipk_sekarang = 0.0

    sisa_sks = max(0, total_sks_lulus - sks_ditempuh)
    selisih_target = ipk_sekarang - target_ipk

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric(
            label="IPK Saat Ini",
            value=f"{ipk_sekarang:.2f}",
            delta=f"{selisih_target:+.2f} dari Target ({target_ipk:.2f})" if sks_ditempuh > 0 else f"Target: {target_ipk:.2f}"
        )
    with m2:
        st.metric(label="Total SKS Ditempuh", value=f"{sks_ditempuh} SKS", delta=f"Syarat Lulus: {total_sks_lulus} SKS", delta_color="off")
    with m3:
        st.metric(label="Sisa SKS Menuju Lulus", value=f"{sisa_sks} SKS")

    st.divider()
    st.subheader("➕ Input Nilai Mata Kuliah")

    if profil["prodi"] == "Teknik Geofisika":
        col1, col2, col3, col4, col5 = st.columns([1.1, 3.2, 1.0, 1.2, 1.2])
        with col1:
            sem_pilih = st.selectbox("Semester", options=list(range(1, 9)), key="sem_tg")
        with col2:
            opsi_mk = [f"{row['kode']} - {row['nama']}" for _, row in df_kurikulum.iterrows()]
            mk_terpilih = st.selectbox("Pilih Mata Kuliah (Ketik untuk mencari)", options=opsi_mk, key="mk_tg")
            idx_mk = opsi_mk.index(mk_terpilih)
            sks_default = int(df_kurikulum.iloc[idx_mk]["sks"])
            nama_mk_bersih = df_kurikulum.iloc[idx_mk]["nama"]
        with col3:
            sks_input = st.number_input("SKS", min_value=1, max_value=6, value=sks_default, key=f"sks_tg_{idx_mk}")
        with col4:
            nilai_huruf = st.selectbox("Nilai", options=list(BOBOT_NILAI.keys()), key="nilai_tg")
        with col5:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Tambah MK", use_container_width=True, type="primary"):
                st.session_state.daftar_nilai.append({
                    "Semester": sem_pilih,
                    "Mata Kuliah": nama_mk_bersih,
                    "SKS": sks_input,
                    "Nilai": nilai_huruf,
                    "Bobot": BOBOT_NILAI[nilai_huruf],
                    "Mutu": sks_input * BOBOT_NILAI[nilai_huruf]
                })
                st.rerun()
    else:
        col1, col2, col3, col4, col5 = st.columns([1.1, 3.2, 1.0, 1.2, 1.2])
        with col1:
            sem_pilih = st.selectbox("Semester", options=list(range(1, 9)), key="sem_lain")
        with col2:
            nama_mk_manual = st.text_input("Nama Mata Kuliah", placeholder="Ketik nama mata kuliah...", key="mk_lain")
        with col3:
            sks_input = st.number_input("SKS", min_value=1, max_value=6, value=3, key="sks_lain")
        with col4:
            nilai_huruf = st.selectbox("Nilai", options=list(BOBOT_NILAI.keys()), key="nilai_lain")
        with col5:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Tambah MK", use_container_width=True, type="primary"):
                if not nama_mk_manual.strip():
                    st.warning("Nama mata kuliah tidak boleh kosong.")
                else:
                    st.session_state.daftar_nilai.append({
                        "Semester": sem_pilih,
                        "Mata Kuliah": nama_mk_manual.strip(),
                        "SKS": sks_input,
                        "Nilai": nilai_huruf,
                        "Bobot": BOBOT_NILAI[nilai_huruf],
                        "Mutu": sks_input * BOBOT_NILAI[nilai_huruf]
                    })
                    st.rerun()

    st.divider()
    st.subheader("🎯 Rekomendasi Strategi SKS Optimal (Linear Programming)")

    sks_target_hitung = sisa_sks if mode_simulasi == "Seluruh Sisa SKS Menuju Lulus" else min(sks_semester_depan, sisa_sks)
    hasil_opt = hitung_strategi_sks(sks_ditempuh, poin_total, sks_target_hitung, target_ipk)

    if hasil_opt["status"] == "lulus":
        st.success("🎉 Selamat! Total SKS kelulusan sudah terpenuhi.")
    elif hasil_opt["status"] == "tidak_tercapai":
        max_ipk_mungkin = (poin_total + (sks_target_hitung * 4.0)) / (sks_ditempuh + sks_target_hitung)
        st.warning(
            f"⚠️ Target IPK **{target_ipk:.2f}** belum bisa dicapai pada rentang **{sks_target_hitung} SKS** ini "
            f"(IPK maksimal yang bisa diraih jika semua nilai A adalah **{max_ipk_mungkin:.2f}**)."
        )
    else:
        st.info(f"Strategi kombinasi nilai paling ringan untuk mencapai target IPK **{target_ipk:.2f}** pada **{sks_target_hitung} SKS** berikutnya:")
        k1, k2, k3, k4, k5 = st.columns(5)
        k1.metric("Minimal Nilai A (4.0)", f"{hasil_opt['A']} SKS")
        k2.metric("Minimal Nilai AB (3.5)", f"{hasil_opt['AB']} SKS")
        k3.metric("Minimal Nilai B (3.0)", f"{hasil_opt['B']} SKS")
        k4.metric("Minimal Nilai BC (2.5)", f"{hasil_opt['BC']} SKS")
        k5.metric("Minimal Nilai C (2.0)", f"{hasil_opt['C']} SKS")

    st.divider()
    st.subheader("📈 Grafik Analisis Performa & Distribusi Nilai")

    g1, g2 = st.columns(2)
    with g1:
        if not df_nilai.empty:
            df_ips = (
                df_nilai.groupby("Semester")
                .apply(lambda x: x["Mutu"].sum() / x["SKS"].sum())
                .reset_index(name="IPS")
                .sort_values("Semester")
            )
        else:
            df_ips = pd.DataFrame()
        st.pyplot(vis.plot_tren_ips(df_ips))

    with g2:
        st.pyplot(vis.plot_distribusi_nilai(df_nilai))

    st.divider()
    st.subheader("📋 Daftar Mata Kuliah yang Sudah Diinput")

    if not df_nilai.empty:
        df_tampil = df_nilai[["Semester", "Mata Kuliah", "SKS", "Nilai", "Mutu"]].sort_values("Semester").reset_index(drop=True)
        st.dataframe(df_tampil, use_container_width=True)

        opsi_hapus = [f"Sem {row['Semester']} - {row['Mata Kuliah']} ({row['Nilai']})" for _, row in df_nilai.iterrows()]
        col_h1, col_h2 = st.columns([3, 1])
        with col_h1:
            mk_dihapus = st.selectbox("Pilih mata kuliah jika ingin menghapus salah satu:", options=opsi_hapus)
        with col_h2:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Hapus MK Terpilih", use_container_width=True):
                idx_hapus = opsi_hapus.index(mk_dihapus)
                st.session_state.daftar_nilai.pop(idx_hapus)
                st.rerun()
    else:
        st.caption("Belum ada mata kuliah yang ditambahkan. Silakan input nilai di atas.")