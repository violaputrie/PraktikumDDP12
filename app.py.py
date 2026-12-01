from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan kantin")

# Membaca dataset dan hitung omzet penjualan
data = pd.read_csv(
    Path(__file__).with_name("penjualan_kantin.csv"), 
    parse_dates=["tanggal"]
)
data["omzet"] = data["harga_satuan"]= data["jumlah"]

# Filter di sidebar
periode = st.sidebar.date_input(
    "Pilih periode tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("Silakan pilih periode tanggal yang valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("tidak ada data penjualan pada periode ini.")
    st.stop()

# Dua metrik  utama: omzet dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omzet = f"Rp {data['omzet'].sum():,.0f}".replace(",", ".")
kolom1.metric("omzet penjualan", omzet)
kolom2.metric("jumlah penjualan", f"{data['jumlah'].sum()} unit")

# Grafik dan total penjualan
st.subheader("omzet per hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("Rincian Penjualan")
st.data_editor(data, hide_index=True)