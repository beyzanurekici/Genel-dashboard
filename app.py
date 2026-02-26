import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sayfa başlığı
st.markdown("<h1 style='text-align: center; color: navy;'>Genel Dashboard Örneği</h1>", unsafe_allow_html=True)

# ---------- ÖRNEK VERİ OLUŞTURMA ----------
data = {
    "Kategori": ["A", "B", "C", "D", "E"],
    "Miktar": [120, 85, 150, 95, 60],
    "Değer": [3000, 4500, 2000, 5000, 3500],
    "Puan": [4.2, 3.8, 4.5, 4.0, 4.7]
}
df = pd.DataFrame(data)

st.subheader("Veri Tablosu")
st.write(df)

# ---------- KATEGORİ FİLTRESİ ----------
kategoriler = df['Kategori'].unique().tolist()
secili_kategoriler = st.multiselect(
    "Gösterilecek kategorileri seç", kategoriler, default=kategoriler
)
df_filtreli = df[df['Kategori'].isin(secili_kategoriler)]

st.subheader("Filtrelenmiş Tablo")
st.write(df_filtreli)

# ---------- GRAFİKLER (İKİ SÜTUNLU) ----------
numeric_cols = df_filtreli.select_dtypes(include=['float64', 'int64']).columns
if len(numeric_cols) > 0:
    col = st.selectbox("Grafik için sütun seç", numeric_cols)
    
    # İki sütunlu layout
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h3 style='color: teal;'>Histogram</h3>", unsafe_allow_html=True)
        fig1, ax1 = plt.subplots()
        sns.histplot(df_filtreli[col], ax=ax1, color='skyblue')
        st.pyplot(fig1)
    
    with col2:
        st.markdown("<h3 style='color: purple;'>Boxplot</h3>", unsafe_allow_html=True)
        fig2, ax2 = plt.subplots()
        sns.boxplot(x=df_filtreli[col], ax=ax2, color='lightgreen')
        st.pyplot(fig2)