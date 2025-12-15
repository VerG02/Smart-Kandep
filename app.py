import streamlit as st
import pandas as pd

# -----------------------------
# KONFIGURASI HALAMAN
# -----------------------------
st.set_page_config(page_title="Smart Kandep", page_icon="🍲")

# -----------------------------
# 1. DATASET MANUAL (PENGGANTI EXCEL)
# -----------------------------
# Ini data simulasi biar aplikasi tetap jalan walau file Excel tidak ada
data_dummy = [
    {
        "Nama Tenant": "Seblak HoT",
        "Kategori": "Makanan Berat",
        "Rata-rata Harga": 15000,
        "Rating": 4.8,
        "Popularitas": 120, # jumlah pembeli
        "Tags": ["Pedas", "Kuah", "Gurih"]
    },
    {
        "Nama Tenant": "Mie Ayam Jayabaya",
        "Kategori": "Makanan Berat",
        "Rata-rata Harga": 18000,
        "Rating": 4.5,
        "Popularitas": 95,
        "Tags": ["Mie", "Asin", "Kenyang"]
    },
    {
        "Nama Tenant": "Garboy 88",
        "Kategori": "Minuman",
        "Rata-rata Harga": 10000,
        "Rating": 4.6,
        "Popularitas": 150,
        "Tags": ["Manis", "Segar", "Dingin"]
    },
    {
        "Nama Tenant": "Bang Doel",
        "Kategori": "Camilan",
        "Rata-rata Harga": 8000,
        "Rating": 4.3,
        "Popularitas": 80,
        "Tags": ["Gorengan", "Cepat Saji"]
    },
    {
        "Nama Tenant": "Ayam Geprek Kalbis",
        "Kategori": "Makanan Berat",
        "Rata-rata Harga": 22000,
        "Rating": 4.7,
        "Popularitas": 110,
        "Tags": ["Pedas", "Ayam", "Nasi"]
    }
]

# Ubah jadi DataFrame (Tabel)
df = pd.DataFrame(data_dummy)

# -----------------------------
# UI & JUDUL
# -----------------------------
st.title("🍊 Smart Kandep")
st.markdown("### Sistem Rekomendasi Tenant Kandep Berbasis AI")
st.markdown("Aplikasi ini membantu kamu memilih makanan berdasarkan **Budget** dan **Popularitas**.")
st.divider()

# -----------------------------
# SIDEBAR: INPUT USER
# -----------------------------
st.sidebar.header("🔍 Filter Pencarian")

# Input Budget
budget_user = st.sidebar.slider(
    "Maksimal Budget (Rp)",
    min_value=5000,
    max_value=30000,
    step=1000,
    value=20000
)

# Input Kategori
kategori_list = ["Semua"] + list(df["Kategori"].unique())
kategori_user = st.sidebar.selectbox("Pilih Kategori", options=kategori_list)

# -----------------------------
# LOGIKA FILTERING (AI SEDERHANA)
# -----------------------------
# 1. Filter berdasarkan Budget
hasil_filter = df[df["Rata-rata Harga"] <= budget_user]

# 2. Filter berdasarkan Kategori (Kalau user tidak pilih 'Semua')
if kategori_user != "Semua":
    hasil_filter = hasil_filter[hasil_filter["Kategori"] == kategori_user]

# 3. Urutkan berdasarkan Rating Tertinggi (Rekomendasi Terbaik)
hasil_rekomendasi = hasil_filter.sort_values(by="Rating", ascending=False)

# -----------------------------
# OUTPUT HASIL
# -----------------------------
st.subheader(f"📋 Rekomendasi untuk Budget Rp {budget_user:,}")

if hasil_rekomendasi.empty:
    st.warning("Yah, tidak ada tenant yang sesuai budget kamu. Coba naikkan sedikit!")
else:
    # Tampilkan pakai Kartu (Container)
    for index, row in hasil_rekomendasi.iterrows():
        with st.container():
            # Buat layout kolom: Kiri (Info), Kanan (Skor)
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.subheader(f"🍴 {row['Nama Tenant']}")
                st.caption(f"Kategori: {row['Kategori']}")
                st.write(f"💰 Harga: **Rp {row['Rata-rata Harga']:,}**")
                
                # Tampilkan Tags
                tags_str = " ".join([f"`{t}`" for t in row['Tags']])
                st.markdown(tags_str)

            with col2:
                st.metric("Rating", f"⭐ {row['Rating']}")
                st.metric("Populer", f"🔥 {row['Popularitas']}")
            
            st.divider()

# Footer
st.caption("Prototipe Sistem Rekomendasi - Kelompok 1 Sains Data")