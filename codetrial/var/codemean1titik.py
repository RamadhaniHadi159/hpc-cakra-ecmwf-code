import pandas as pd

# =============================
# 1. Load data hasil extract
# =============================
df = pd.read_csv("output_fix_meanaod.txt", sep=r"\s+")

# =============================
# 2. Tetapkan titik lokasi
# =============================
target_lat = -6.55
target_lon = 111.0

# Filter 1 titik koordinat
df_point = df[(df["latitude"] == target_lat) & (df["longitude"] == target_lon)]

# Pastikan format tanggal benar
df_point["date"] = pd.to_datetime(df_point["date"])

# =============================
# 3. Daftar variabel yang dihitung
# =============================
vars_list = ["sp","tc_hno3","tcno2","tc_no","gtco3","tcwv","aod_mean"]

# =============================
# 4. Hitung mean & std harian
# =============================
daily_mean = df_point.groupby(df_point["date"].dt.date)[vars_list].mean()
daily_std  = df_point.groupby(df_point["date"].dt.date)[vars_list].std()

# Rename kolom std
daily_std = daily_std.add_suffix("_sd")

# =============================
# 5. Gabungkan mean + std
# =============================
df_daily = pd.concat([daily_mean, daily_std], axis=1)

# =============================
# 6. Urutkan kolom mean → sd
# =============================
ordered_cols = []

for v in vars_list:
    ordered_cols.append(v)
    ordered_cols.append(v + "_sd")

# Tambahkan lat lon di akhir
ordered_cols += ["latitude", "longitude"]

# Tambahkan lat/lon tetap
df_daily["latitude"] = target_lat
df_daily["longitude"] = target_lon

# Terapkan urutan kolom
df_daily = df_daily[ordered_cols]

# =============================
# 7. Simpan ke file
# =============================
df_daily.to_csv("daily_mean_point_with_sd.txt", sep="\t")

print(df_daily)
