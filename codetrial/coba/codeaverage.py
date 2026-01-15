import pandas as pd
import numpy as np

# 1. BACA DATASET
input_file = "datasetpendukung.txt"
output_file = "datasetpendukung_average.txt"

df = pd.read_csv(input_file, sep=r"\s+")

# 2. MENDETEKSI KOLOM DATE
if "date" in df.columns:
    df["datetime"] = pd.to_datetime(df["date"])    

elif "valid_time" in df.columns:
    df["datetime"] = pd.to_datetime(df["valid_time"])    

elif "time" in df.columns:
    df["datetime"] = pd.to_datetime(df["time"])    

else:
    raise ValueError("Kolom date, valid_time, atau time tidak ditemukan dalam dataset.")

df ["date"] = df["datetime"].dt.date

# 3. RATA-RATA AOD dan VARIABEL LAIN PERHARI
# Daftar kolom AOD 
aod_cols = ['aod469','aod550','aod670','aod865','aod1240']

df ['aod_mean'] = df [aod_cols].mean(axis=1)

df = df.drop(columns=aod_cols)

# Hitung rata-rata perhari untuk semua variabel numerik
df_harian = (
    df
    .groupby(["date", "latitude", "longitude"], as_index=False)
    .agg({
        "t2m": "mean",
        "d2m": "mean",
        "aod_mean": "mean",
        "tcwv": "mean",
    })
    )

# Batasi 3 Angka Dibelakang Koma
df_harian = df_harian.round(3)

# 4. URUTKAN DATA
df_harian = df_harian.sort_values(
    by=["date", "latitude", "longitude"],
    ascending=[True, False, True]
)

# 5. SIMPAN HASIL RATA-RATA PERHARI
df_harian.to_csv(output_file, sep="\t", index=False)

print("Selesai! File disimpan sebagai", output_file)
print("File Output:", output_file)