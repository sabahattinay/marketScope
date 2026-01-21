import streamlit as st
import yfinance as yf
import pandas as pd

# 1. Sayfa Ayarları
st.set_page_config(page_title="MarketScope", layout="wide")

st.title("📈 MarketScope: Financial Intelligence")
st.markdown("---")

# 2. Sidebar
st.sidebar.header("Filtreler")
symbol = st.sidebar.text_input("Hisse Kodu Girin", value="THYAO.IS")

if symbol:
    st.subheader(f"{symbol} Analizi")
    
    with st.spinner('Veriler canlı çekiliyor...'):
        try:
            # YÖNTEM DEĞİŞİKLİĞİ: yf.download yerine yf.Ticker kullanıyoruz.
            # Bu yöntem tekil hisseler için daha stabildir.
            ticker_obj = yf.Ticker(symbol)
            
            # Geçmiş veriyi çek
            stock_data = ticker_obj.history(period="1y")
            
            # Veri kontrolü
            if not stock_data.empty:
                # Son kapanış fiyatını al
                last_price = stock_data['Close'].iloc[-1]
                
                # Fiyatı göster (Büyük Metrik)
                st.metric(label="Son Fiyat", value=f"{last_price:.2f} TL")
                
                # Grafiği Çiz
                st.line_chart(stock_data['Close'])
                
                # Tabloyu Göster
                with st.expander("Detaylı Veri Tablosunu Gör"):
                    st.dataframe(stock_data.tail())
            
            else:
                st.error(f"'{symbol}' için veri bulunamadı.")
                st.info("İpucu: BIST hisseleri için sonuna .IS eklemeyi unutmayın (Örn: THYAO.IS). Apple için: AAPL")

        except Exception as e:
            st.error(f"Bir hata oluştu: {e}")
            # Hatayı terminale de yazdıralım ki VS Code'dan görebilelim
            print(f"HATA DETAYI: {e}")