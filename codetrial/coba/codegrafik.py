import pandas as pd
import matplotlib.pyplot as plt

# ============================
# 1. Load data harian
# ============================
df = pd.read_csv("datasetpendukung_1titik_harian.txt", sep="\t")

# pastikan kolom date ke datetime
df["date"] = pd.to_datetime(df["date"])

# ============================
# 2. Pilih 1 variabel + SD-nya
# ============================
var = "aod_mean"       # <-- ganti nama variabel jika perlu

# ============================
# 3. Plot grafik
# ============================
plt.figure(figsize=(12,5))

# Garis utama
plt.plot(
    df["date"], 
    df[var],
    marker="o",
    linewidth=1.8,
    color="red",
    label=var
)

# ============================
# 4. Label dan tampilan
# ============================
plt.title("AOD (Aerosol Optical Depth)", fontsize=14)
plt.xlabel
plt.ylabel(f"{var} (-)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig("grafik_parameter_AOD.png", dpi=500)
plt.show()