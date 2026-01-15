import xarray as xr
import pandas as pd

# ============================================================
# 1. BACA DATASET
# ============================================================
ds = xr.open_dataset("data_sfc.nc")   # ganti nama file nc
df = ds.to_dataframe().reset_index()

# ============================================================
# 2. PROSES KOLOM WAKTU
# ============================================================
df['valid_time'] = pd.to_datetime(df['valid_time'])

df['date'] = df['valid_time'].dt.date
df['time'] = df['valid_time'].dt.time

# ============================================================
# 3. SUSUN ULANG KOLOM SESUAI PERMINTAAN
# ============================================================
final_cols = [
    'date', 'time', 'latitude', 'longitude','aod469','aod550','aod670','aod865','aod1240'
]

df_out = df[final_cols]

# ============================================================
# 4. SIMPAN KE TXT
# ============================================================
df_out.to_csv("dataaod.txt", sep="\t", index=False)

print("✔ Berhasil! File dibuat: dataaod.txt")
