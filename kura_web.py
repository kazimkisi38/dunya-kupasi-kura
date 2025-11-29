import streamlit as st
import random
import time

# --- SAYFA AYARLARI ---
st.set_page_config(layout="wide", page_title="2026 World Cup Official Draw")

# --- CSS İLE ÖZEL TASARIM (MAVİ - YEŞİL - KIRMIZI) ---
st.markdown("""
<style>
    /* Üst boşluğu al */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* GRUP KARTI (Çerçeve) */
    .draw-card {
        border: none; /* Dış çerçeveyi kaldırdık, daha temiz */
        border-radius: 4px; /* Hafif yuvarlak köşeler */
        margin-bottom: 25px;
        background-color: transparent; 
        box-shadow: 0 4px 8px rgba(0,0,0,0.1); /* Hafif gölge */
        overflow: hidden; /* Taşmaları gizle */
    }
    
    /* HEADER (MAVİ - ABD) */
    .card-header {
        background-color: #0984e3;
        color: white;
        padding: 15px;
        text-align: center;
        font-family: 'Arial Black', sans-serif;
        font-size: 20px;
        text-transform: uppercase;
        letter-spacing: 1px;
        border-bottom: 2px solid #0767b3; /* Hafif koyu bir alt çizgi */
    }
    
    /* GÖVDE (YEŞİL ZEMİN) */
    .card-body {
        background-color: #00a884; /* Biraz daha canlı bir yeşil arka plan */
        padding: 2px 0; /* Üstten alttan çok ince boşluk */
    }
    
    /* TAKIM İSMİ KUTUSU */
    .team-name {
        padding: 14px; /* İç boşluğu artırdık */
        text-align: center;
        color: white;
        font-family: 'Arial', sans-serif;
        font-weight: bold;
        font-size: 18px;
        background-color: #00b894; /* Ana yeşil renk */
        margin-bottom: 2px; /* Kutular arasına 2px boşluk! İşte sihir bu */
        border-bottom: 1px solid rgba(255,255,255,0.1); /* Çok ince bir çizgi daha */
    }
    
    /* Son takımın altındaki boşluğu ve çizgiyi kaldır */
    .team-name:last-child {
        margin-bottom: 0;
        border-bottom: none;
    }

    /* FOOTER (KIRMIZI - KANADA) */
    .card-footer {
        background-color: #c0392b;
        color: white;
        padding: 12px;
        text-align: center;
        font-family: 'Verdana', sans-serif;
        font-size: 11px;
        font-weight: bold;
        letter-spacing: 1.5px;
        border-top: 2px solid #a33025; /* Hafif koyu bir üst çizgi */
    }
    
    /* BAŞLIK VE BUTON STİLİ */
    .main-title {
        text-align: center;
        font-family: 'Impact', sans-serif;
        color: white; /* Başlığı beyaz yaptık, koyu temada daha iyi durur */
        font-size: 50px;
        margin-bottom: 0px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5); /* Gölge efekti */
    }
    .sub-title {
        text-align: center;
        color: #b2bec3;
        font-family: 'Consolas', monospace;
        font-size: 14px;
        margin-bottom: 30px;
    }
    
    /* BUTON */
    .stButton>button {
        width: 100%;
        background-color: #e17055;
        color: white;
        font-size: 22px;
        font-weight: bold;
        padding: 14px;
        border-radius: 8px;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.2);
        transition: all 0.3s ease; /* Yumuşak geçiş efekti */
    }
    .stButton>button:hover {
        background-color: #d63031;
        transform: translateY(-2px); /* Üzerine gelince hafif yukarı kalksın */
        box-shadow: 0 6px 8px rgba(0,0,0,0.3);
    }
</style>
""", unsafe_allow_html=True)

# --- VERİLER ---
liste_1 = ["Kanada", "Meksika", "ABD", "İspanya", "Arjantin", "Fransa", "İngiltere", "Brezilya", "Portekiz", "Hollanda", "Belçika", "Almanya"]
liste_2 = ["Hırvatistan", "Fas", "Kolombiya", "Uruguay", "İsviçre", "Japonya", "Senegal", "İran", "Güney Kore", "Ekvador", "Avusturya", "Avustralya"]
liste_3 = ["Norveç", "Panama", "Mısır", "Cezayir", "İskoçya", "Paraguay", "Tunus", "Fildişi Sahili", "Özbekistan", "Katar", "Suudi Arabistan", "Güney Afrika"]
liste_4 = ["Ürdün", "Yeşil Burun Adaları", "Gana", "Curaçao", "Haiti", "Yeni Zelenda", "Türkiye", "İtalya", "Danimarka", "İsveç", "Kongo", "Bolivya"]

kita_sozlugu = {
    "Fas": "Afrika", "Mısır": "Afrika", "Tunus": "Afrika", "Cezayir": "Afrika", "Gana": "Afrika", "Yeşil Burun Adaları": "Afrika", "Güney Afrika": "Afrika", "Senegal": "Afrika", "Fildişi Sahili": "Afrika", "Kongo": "Afrika",
    "Japonya": "Asya", "İran": "Asya", "Güney Kore": "Asya", "Avustralya": "Asya", "Ürdün": "Asya", "Özbekistan": "Asya", "Suudi Arabistan": "Asya", "Katar": "Asya", "Yeni Zelenda": "Asya", 
    "İngiltere": "Avrupa", "Fransa": "Avrupa", "İspanya": "Avrupa", "Almanya": "Avrupa", "Hollanda": "Avrupa", "Portekiz": "Avrupa", "Belçika": "Avrupa", "Avusturya": "Avrupa", "İsviçre": "Avrupa", "Hırvatistan": "Avrupa", "Norveç": "Avrupa", "İskoçya": "Avrupa", "İtalya": "Avrupa", "Türkiye": "Avrupa", "Danimarka": "Avrupa", "İsveç": "Avrupa",
    "Bolivya": "G.Amerika", "Arjantin": "G.Amerika", "Brezilya": "G.Amerika", "Kolombiya": "G.Amerika", "Ekvador": "G.Amerika", "Uruguay": "G.Amerika", "Paraguay": "G.Amerika",
    "Curaçao": "K.Amerika", "Haiti": "K.Amerika", "ABD": "K.Amerika", "Kanada": "K.Amerika", "Meksika": "K.Amerika", "Panama": "K.Amerika" 
}

grup_isimleri = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L"]

def uygunluk_kontrolu(grup_listesi, yeni_takim):
    yeni_takim_kitasi = kita_sozlugu.get(yeni_takim, "Bilinmiyor")
    kita_sayaci = 0
    for takim in grup_listesi:
        if kita_sozlugu.get(takim) == yeni_takim_kitasi:
            kita_sayaci += 1
    if yeni_takim_kitasi == "Avrupa":
        if kita_sayaci >= 2: return False
    else:
        if kita_sayaci >= 1: return False
    return True

# --- OTURUM ---
if 'gruplar' not in st.session_state:
    st.session_state.gruplar = None

# --- BAŞLIK ---
st.markdown("<div class='main-title'>WORLD CUP 2026 OFFICIAL DRAW</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>FIFA OFFICIAL PROCEDURE SIMULATOR</div>", unsafe_allow_html=True)

# --- BUTON ---
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    # Butona biraz daha profesyonel bir metin ekleyelim
    if st.button("KURAYI BAŞLAT / START OFFICIAL DRAW"):
        with st.spinner('Toplar Karıştırılıyor... / Shuffling Pots...'):
            time.sleep(0.8) 
            
            # ALGORİTMA
            max_deneme = 10000 
            basarili = False
            dagitilmis_gruplar = []

            for deneme in range(max_deneme):
                t1 = liste_1.copy(); random.shuffle(t1)
                t2 = liste_2.copy(); random.shuffle(t2)
                t3 = liste_3.copy(); random.shuffle(t3)
                t4 = liste_4.copy(); random.shuffle(t4)
                
                gruplar = [[] for _ in range(12)]
                for i in range(12): gruplar[i].append(t1[i])
                    
                torbalar = [t2, t3, t4]
                hata_var = False
                
                for mevcut_torba in torbalar:
                    temp_torba = mevcut_torba.copy()
                    for i in range(12): 
                        uygun_takim_bulundu = False
                        for aday in temp_torba:
                            if uygunluk_kontrolu(gruplar[i], aday):
                                gruplar[i].append(aday)
                                temp_torba.remove(aday)
                                uygun_takim_bulundu = True
                                break
                        if not uygun_takim_bulundu:
                            hata_var = True; break
                    if hata_var: break
                
                if not hata_var:
                    dagitilmis_gruplar = gruplar
                    basarili = True
                    break
            
            if basarili:
                st.session_state.gruplar = dagitilmis_gruplar
                # Başarı mesajını daha şık bir kutu içinde gösterelim
                st.success(f"✓ Kura İşlemi Başarıyla Tamamlandı! (Algoritma {deneme+1} denemede uygun bir dağılım buldu.)")
            else:
                st.error("X Kura Hatası: Uygun bir dağılım bulunamadı. Lütfen tekrar deneyin.")

# --- SONUÇLAR ---
if st.session_state.gruplar:
    gruplar = st.session_state.gruplar
    
    # 3 Satır x 4 Sütun
    for row in range(3):
        cols = st.columns(4)
        for col_idx in range(4):
            grup_index = row * 4 + col_idx
            if grup_index < 12:
                grup_harfi = grup_isimleri[grup_index]
                takimlar = gruplar[grup_index]
                
                html_code = f"""
                <div class="draw-card">
                    <div class="card-header">GROUP {grup_harfi}</div>
                    <div class="card-body">
                        <div class="team-name">{takimlar[0]}</div>
                        <div class="team-name">{takimlar[1]}</div>
                        <div class="team-name">{takimlar[2]}</div>
                        <div class="team-name">{takimlar[3]}</div>
                    </div>
                    <div class="card-footer">CANADA • MEXICO • USA | 2026</div>
                </div>
                """
                cols[col_idx].markdown(html_code, unsafe_allow_html=True)