import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "data" / "latin_threats.json"



def load_data():
    """JSON dosyasını okur. Yoksa boş liste döner."""
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(data):
    """Listeyi JSON dosyasına yazar."""
    DATA_FILE.parent.mkdir(exist_ok=True)  # data/ klasörünü oluştur
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
