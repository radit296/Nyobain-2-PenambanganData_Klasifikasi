# Praktek 2: Air Quality Classification

Praktek ini bertujuan mengklasifikasikan kualitas udara di suatu kota menjadi **"Clean"** atau **"Polluted"** berdasarkan tingkat polusi air, menggunakan algoritma **Decision Tree**.

## Dataset

- **File:** `cities_air_quality_water_pollution.18-10-2021 (1).csv`
- **Preprocessing:**
  - Labeling manual: Jika `AirQuality` > 80 maka label **1 (Clean)**, selain itu **0 (Polluted)**.

## Teknologi

- Python
- Pandas (Data Manipulation)
- Scikit-Learn (DecisionTreeClassifier, Confusion Matrix)
- Seaborn (Visualisasi Heatmap)

## Cara Menjalankan

Pastikan terminal berada di folder ini, lalu jalankan:

```bash
python praktek_klasifikasi.py
```
