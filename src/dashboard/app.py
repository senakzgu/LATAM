import streamlit as st
import json
import re
from pathlib import Path
from datetime import datetime

# ---------------------------------------------------------
#  PATH AYARI
# ---------------------------------------------------------

# /proje/src/dashboard/app.py → parents[1] → /proje/src
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR.parents[0] / "data" / "latin_threats.json"

KEYWORD_DIR = BASE_DIR / "keywords"

# ---------------------------------------------------------
#  KEYWORD + REGEX DOSYALARINI YÜKLE
# ---------------------------------------------------------

COUNTRY_KEYWORDS = json.loads((KEYWORD_DIR / "countries.json").read_text(encoding="utf-8"))
ATTACK_KEYWORDS = json.loads((KEYWORD_DIR / "attacks.json").read_text(encoding="utf-8"))

COUNTRY_REGEX = json.loads((KEYWORD_DIR / "countries_regex.json").read_text(encoding="utf-8"))
ATTACK_REGEX = json.loads((KEYWORD_DIR / "attacks_regex.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------
#  TESPİT FONKSİYONLARI (REGEX → KEYWORD → FALLBACK)
# ---------------------------------------------------------

def detect_country(text):
    text = text.lower()

    # 1) REGEX
    for country, patterns in COUNTRY_REGEX.items():
        if any(re.search(pattern, text) for pattern in patterns):
            return country

    # 2) KEYWORD
    for country, keywords in COUNTRY_KEYWORDS.items():
        if any(k in text for k in keywords):
            return country

    return "Unknown"


def detect_attack_type(text):
    text = text.lower()

    # 1) REGEX
    for attack, patterns in ATTACK_REGEX.items():
        if any(re.search(pattern, text) for pattern in patterns):
            return attack

    # 2) KEYWORD
    for attack, keywords in ATTACK_KEYWORDS.items():
        if any(k in text for k in keywords):
            return attack

    return "Other"

# ---------------------------------------------------------
#  DASHBOARD ARAYÜZÜ
# ---------------------------------------------------------

st.title("Latin America Cyber Threat Dashboard")

tabs = st.tabs(["Genel", "Haberler"])

# =========================================================
#  1) GENEL SEKME
# =========================================================

with tabs[0]:

    st.subheader("Genel Analizler")

    if DATA_FILE.exists():
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

        country_counts = {}
        attack_counts = {}

        for item in data:
            text = f"{item['title']} {item['summary']}"

            c = detect_country(text)
            a = detect_attack_type(text)

            country_counts[c] = country_counts.get(c, 0) + 1
            attack_counts[a] = attack_counts.get(a, 0) + 1

        st.subheader("Ülkelere Göre Saldırı Dağılımı")
        st.bar_chart(country_counts)

        st.subheader("Saldırı Tiplerine Göre Dağılım")
        st.bar_chart(attack_counts)

    else:
        st.warning("Veri dosyası bulunamadı.")


# =========================================================
#  2) HABERLER SEKME — ALT KISIM HER ZAMAN SABİT
# =========================================================

with tabs[1]:

    st.subheader("Tarih Aralığına Göre Filtreleme")

    col1, col2 = st.columns(2)
    start_date = col1.date_input("Başlangıç Tarihi", value=None)
    end_date = col2.date_input("Bitiş Tarihi", value=None)

    if DATA_FILE.exists():
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

        # ISO → datetime dönüşümü
        for item in data:
            if item.get("published"):
                try:
                    item["published_dt"] = datetime.fromisoformat(item["published"])
                except:
                    item["published_dt"] = None
            else:
                item["published_dt"] = None

        filtered = data

        # Başlangıç tarih filtresi
        if start_date:
            filtered = [
                i for i in filtered
                if i["published_dt"] and i["published_dt"].date() >= start_date
            ]

        # Bitiş tarih filtresi
        if end_date:
            filtered = [
                i for i in filtered
                if i["published_dt"] and i["published_dt"].date() <= end_date
            ]

        st.subheader("Haberler")

        # Tarihe göre sıralama
        sorted_items = sorted(
            filtered,
            key=lambda x: x.get("published_dt") or datetime.min,
            reverse=True
        )

        # HABERLER HER ZAMAN EN ALTTA ✨
        for item in sorted_items:
            with st.expander(item["title"]):
                st.write("Kaynak:", item["source"])
                st.write("Tarih:", item["published"])
                st.write("Ülke:", detect_country(item["title"] + " " + item["summary"]))
                st.write("Saldırı Tipi:", detect_attack_type(item["title"] + " " + item["summary"]))
                st.write(item["summary"])
                st.write(f"[Habere Git]({item['link']})")

    else:
        st.warning("Veri bulunamadı.")
