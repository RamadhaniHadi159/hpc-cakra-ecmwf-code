import pandas as pd
import matplotlib.pyplot as plt

# ============================
# 1. Load data harian + SD
# ============================
df = pd.read_csv("daily_mean_point_with_sd_fix.txt", sep="\t")

# pastikan kolom date ke datetime
df["date"] = pd.to_datetime(df["date"])

# ============================
# 2. Pilih 1 variabel + SD-nya
# ============================
var = "tcwv"       # <-- ganti nama variabel jika perlu
var_sd = var + "_sd" # kolom SD otomatis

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

# Error bars
plt.errorbar(
    df["date"],
    df[var],
    yerr=df[var_sd],
    fmt="o",
    ecolor="gray",
    elinewidth=1,
    capsize=3,
    alpha=0.7,
    markersize=0
)

# ============================
# 4. Label dan tampilan
# ============================
plt.title("WV (Water Vapor)", fontsize=14)
plt.xlabel
plt.ylabel(f"{var} (s)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.3)
plt.tight_layout()

plt.savefig("grafik_parameter_WV.png", dpi=300)
plt.show()
