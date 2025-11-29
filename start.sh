#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR" || exit

# venv yoksa oluştur
if [ ! -d "venv" ]; then
    echo ">>> venv oluşturuluyor..."
    python3 -m venv venv
fi

echo ">>> Gereksinimler yükleniyor..."
./venv/bin/pip install -r requirements.txt

echo ">>> LATAM haberleri toplanıyor..."
./venv/bin/python3 -m src.collectors.collector

echo ">>> Dashboard açılıyor..."
./venv/bin/streamlit run src/dashboard/app.py
