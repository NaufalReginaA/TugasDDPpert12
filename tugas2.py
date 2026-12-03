import streamlit as st
import pandas as pd

st.title("Dashboard Pengeluaran Toko Madura")

file = st.sidebar.file_uploader("Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)

    bulan = st.sidebar.selectbox(
        "Pilih Bulan", df["bulan"].unique()
    )

    data = df[df["bulan"] == bulan]

    kol1, kol2 = st.columns(2)

    kol1.metric("Jumlah Data", len(data))

    kol2.metric(
        "Total Pengeluaran",
        f"Rp {data['jumlah_rupiah'].sum():,.0f}"
    )

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])

    with tab1:
        st.dataframe(data)

    with tab2:
        st.bar_chart(
            data,
            x="kategori_pengeluaran",
            y="jumlah_rupiah"
        )

else:
    st.info("Unggah CSV pengeluaran bulanan Toko Madura")