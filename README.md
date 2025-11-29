# Latin America Cyber Threat Intelligence Dashboard 🌎🔎

Bu proje, **Latin Amerika bölgesine yönelik siber tehditleri** otomatik olarak toplayan, sınıflandıran ve görselleştiren bir **Threat Intelligence Dashboard** uygulamasıdır.

Toplanan veriler:

* Latin Amerika odaklı RSS kaynaklarından çekilir
* Ülke tespiti Regex + Keyword Hybrid Engine ile yapılır
* Saldırı tipleri otomatik sınıflandırılır
* Dashboard üzerinden görselleştirilir

Proje tamamen açık kaynak olup, her kullanıcı tarafından kolayca çalıştırılabilir.

---

# 🚀 Özellikler

### ✔ Latin Amerika odaklı siber tehdit haber toplama

Kaynaklar arasında:

* TheHackerNews
* BleepingComputer
* Securelist
* Seguridad América
* Ciberseguridad LATAM
* DiarioTI
* InfoSecurity México
* Rio Times
* CSO Mexico
* América Digital
* …ve daha fazlası

### ✔ Ülke tespiti (Regex + Keyword hibrit motor)

Metinden otomatik ülke çıkarımı:

* Mexico
* Brazil
* Chile
* Colombia
* Peru
* …Latin Amerika’nın tamamı

### ✔ Saldırı tipi analizi

Otomatik olarak tespit edilir:

* Ransomware
* Data Breach
* Phishing
* Malware
* Vulnerability (CVE)
* DDoS
* APT
* Botnet
* Web Attack
* Supply Chain

### ✔ Streamlit Dashboard

Sekmeli arayüz:

1. **Genel:**

   * Ülkelere göre dağılım grafiği
   * Saldırı tiplerine göre dağılım

2. **Haberler:**

   * Tarihe göre filtreleme
   * Kaynak gösterimi
   * Otomatik sınıflandırılmış ülke ve saldırı tipi
   * Link + özet

---

# 📁 Proje Yapısı

```
LATAM/
│
├── start.sh                    # Tek komutla çalıştırma
│
├── data/
│   └── latin_threats.json      # Toplanan veriler
│
├── src/
│   ├── collectors/             # Veri toplama modülleri
│   │   ├── collector.py
│   │   ├── rss_parser.py
│   │   ├── sources.py
│   │   └── latam_filter.py
│   │
│   ├── keywords/               # Keyword + regex dosyaları
│   │   ├── countries.json
│   │   ├── attacks.json
│   │   ├── countries_regex.json
│   │   └── attacks_regex.json
│   │
│   ├── dashboard/
│   │   └── app.py              # Streamlit uygulaması
│   │
│   └── database/
│       └── storage.py
│
└── requirements.txt
```

---

# 🔧 Kurulum

Projeyi klonla:

```bash
git clone https://github.com/KULLANICI/LATAM.git
cd LATAM
```

### Sanal ortam oluştur ve etkinleştir

```bash
python3 -m venv venv
source venv/bin/activate
```

### Gereksinimleri yükle

```bash
pip install -r requirements.txt
```

---

# ▶️ Çalıştırma (Manuel)

### 1) Collector (haber toplama)

```bash
python -m src.collectors.collector
```

### 2) Dashboard

```bash
streamlit run src/dashboard/app.py
```

---

# ▶️ **Tek Komut ile Çalıştırma**

Projenin root dizininde:

```bash
./start.sh
```

Bu komut:

1. venv oluşturur (yoksa)
2. requirements.txt yükler
3. Collector’ı çalıştırır
4. Dashboard’ı başlatır

Tam otomasyon sağlar.

---

# 🧪 Örnek Dashboard Görselleri (istersen ekleyebilirim)

* Ülke dağılım grafiği
* Saldırı tipi grafiği
* Filtreli haber görünümü

İstersen sana özel görseller oluşturayım.

---

# 🌐 Yol Haritası

İsteğe bağlı geliştirilebilir:

* NLP (SpaCy) ile gelişmiş ülke tespiti
* MITRE ATT&CK otomatik eşleştirme
* IOC çıkarma (domain, IP, hash)
* Harita üzerinde LATAM heatmap
* Otomatik takip (cron, launchctl)
* Windows / Docker sürümü

---

# 📄 Lisans

MIT License.

---
