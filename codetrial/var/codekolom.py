import pandas as pd

# =========================
# Load file daily_mean_point
# =========================
df = pd.read_csv("daily_mean_point_with_sd.txt", delim_whitespace=True)

# =========================
# Tentukan urutan kolom
# =========================
ordered_cols = [
    "date", "latitude", "longitude",
    "sp", "sp_sd",
    "tc_hno3", "tc_hno3_sd",
    "tcno2", "tcno2_sd",
    "tc_no", "tc_no_sd",
    "gtco3", "gtco3_sd",
    "tcwv", "tcwv_sd",
    "aod_mean", "aod_mean_sd"
]

# =========================
# Reorder dataframe
# =========================
df = df[ordered_cols]

# =========================
# Simpan hasil
# =========================
df.to_csv("daily_mean_point_with_sd.txt", index=False, sep="\t")

print("File berhasil diurutkan dan disimpan sebagai daily_mean_point_with_sd.txt")
