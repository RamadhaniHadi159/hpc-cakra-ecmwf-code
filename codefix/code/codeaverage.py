import pandas as pd
import numpy as np

# ===============================
# 1. BACA DATASET
# ===============================
input_file = "/media/Data-mahasiswa/ramadhani/ecmwf/datafix/ghi/data/datasetghi1th24_wm2_clean.txt"  # ganti nama file txt
output_file = "/media/Data-mahasiswa/ramadhani/ecmwf/datafix/ghi/data/baru/datasetghi1th_meansd_harian1.txt"  # ganti nama file output

# Membaca file txt dengan pemisah spasi
df = pd.read_csv(input_file, sep=r"\s+")

# ===============================
# 2. MENDETEKSI KOLOM DATE
# ===============================
if "date" in df.columns:
    df["datetime"] = pd.to_datetime(df["date"])

elif "valid_time" in df.columns:
    df["datetime"] = pd.to_datetime(df["valid_time"])
    
elif "time" in df.columns:
    df["datetime"] = pd.to_datetime(df["time"])
    
else:
    raise ValueError("Kolom date, valid_time, atau time tidak ditemukan dalam dataset.")

# Mengubah Kolom Date ke Datetime
df["date"] = df["datetime"].dt.date

# ==========================================
# 3. RATA-RATA DAN STANDART DEVIASI PERHARI
# ==========================================
df_harian = (
    df
    .groupby(["date", "latitude", "longitude"])
    .agg(
        ssrd_wm2=("ssrd_wm2", "mean"),
        ssrd_sd=("ssrd_wm2", lambda x: np.std(x, ddof=1))
    )
    .reset_index()
)

# Batasi 3 Angka Dibelakang Koma
df_harian["ssrd_wm2"] = df_harian["ssrd_wm2"].round(3)
df_harian["ssrd_sd"] = df_harian["ssrd_sd"].round(3)

# ===============================================
# 4. URUTKAN DATA
#    latitude : BESAR → KECIL (utara → selatan)
#    longitude: KECIL → BESAR (barat → timur)
# ===============================================
df_harian = df_harian.sort_values(
    by=["date", "latitude", "longitude"],
    ascending=[True, False, True]
)

# ===================================
# 5. SIMPAN HASIL RATA-RATA PERHARI
# ===================================
df_harian.to_csv(output_file, sep="\t", index=False)

print("Rata-Rata + Standart Deviasi Harian Selesai Dibuat")
print("File Output:", output_file)
