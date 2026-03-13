import streamlit as st
import pandas as pd
import joblib

st.title("📱 Telefon Fiyat Tahmini")

# Model yükle
model = joblib.load('mobile_price_model.pkl')

# Basit input formu
with st.form("tahmin_formu"):
    ram = st.number_input("RAM (MB)", 256, 8000, 2000)
    battery = st.number_input("Batarya (mAh)", 500, 2000, 1500)
    memory = st.number_input("Hafıza (GB)", 2, 128, 32)
    cores = st.selectbox("Çekirdek Sayısı", [1, 2, 4, 6, 8])
    px_height = st.number_input("Ekran Yüksekliği", 0, 2000, 1080)
    px_width = st.number_input("Ekran Genişliği", 0, 2000, 1920)
    
    submitted = st.form_submit_button("Fiyatı Tahmin Et")

if submitted:
    # DataFrame oluştur (diğer özellikler varsayılan)
    input_data = pd.DataFrame([[battery, 1, 2.0, 1, 8, 1, memory, 0.5, 150, 
                                cores, 12, px_height, px_width, ram, 12, 6, 15, 1, 1, 1]],
                             columns=['battery_power', 'blue', 'clock_speed', 'dual_sim', 
                                      'fc', 'four_g', 'int_memory', 'm_dep', 'mobile_wt',
                                      'n_cores', 'pc', 'px_height', 'px_width', 'ram',
                                      'sc_h', 'sc_w', 'talk_time', 'three_g',
                                      'touch_screen', 'wifi'])
    
    # Tahmin
    pred = model.predict(input_data)[0]
    
    # Fiyat aralığı
    fiyatlar = ['0-500 TL (Ucuz)', '500-1000 TL (Orta)', '1000-1500 TL (İyi)', '1500+ TL (Premium)']
    
    st.success(f"💰 **Tahmini Fiyat: {fiyatlar[pred]}**")