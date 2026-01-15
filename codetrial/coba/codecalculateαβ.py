import numpy as np
import pandas as pd
from scipy.stats import linregress

# ==================================
# 1. BACA DATA (hasil extract NC)
# ==================================
df = pd.read_csv(
    "dataaod.txt",
    sep=r"\s+"
)

# ==================================
# 2. PANJANG GELOMBANG (µm)
# ==================================
wavelengths = np.array([0.469, 0.550, 0.670, 0.865, 1.240])
ln_lambda = np.log(wavelengths)

# ==================================
# 3. FUNGSI HITUNG α & β
# ==================================
def hitung_angstrom_multi(aod):
    ln_tau = np.log(aod)

    slope, intercept, r, p, stderr = linregress(ln_lambda, ln_tau)

    alpha = -slope          # α = - slope
    beta = np.exp(intercept)  # β = exp(intercept)

    return alpha, beta

# ==================================
# 4. HITUNG PER 3 JAM
# ==================================
alpha_list = []
beta_list = []

for _, row in df.iterrows():

    aod = np.array([
        row["aod469"],
        row["aod550"],
        row["aod670"],
        row["aod865"],
        row["aod1240"]
    ])

    # Validasi data
    if np.any(aod <= 0) or np.any(np.isnan(aod)):
        alpha_list.append(np.nan)
        beta_list.append(np.nan)
        continue

    alpha, beta = hitung_angstrom_multi(aod)
    alpha_list.append(alpha)
    beta_list.append(beta)

# ==================================
# 5. SIMPAN HASIL
# ==================================
df["α"] = alpha_list
df["β"] = beta_list

# ==================================
# 6. SIMPAN HASIL
# ==================================
df_harian = (
    df
    .groupby(["date", "latitude", "longitude"], as_index=False)
    .agg({
        "aod469": "mean",
        "aod550": "mean",
        "aod670": "mean",
        "aod865": "mean",
        "aod1240": "mean",
        "α": "mean",
        "β": "mean",
    })
)

# URUTKAN DATA
df_harian = df_harian.sort_values(
    by=["date", "latitude", "longitude"],
    ascending=[True, False, True]
)

# Batasi 3 Angka Dibelakang Koma
df_harian = df_harian.round(3)

# ==================================
# 7. SIMPAN HASIL
# ==================================
df_harian.to_csv("data_calculate_angstrom_harian.txt", sep="\t", index=False)

print("✔ α dan β (469–1240 nm) berhasil dihitung")
