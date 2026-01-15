import xarray as xr
import pandas as pd
import numpy as np
from scipy.stats import linregress
from datetime import date

#===========================================================
# 1. BACA DATASET
#===========================================================
ds = xr.open_dataset("data_sfc.nc")   # ganti nama file nc
df = ds.to_dataframe().reset_index()

#===========================================================
# 2. PROSES KOLOM WAKTU
#===========================================================
df['valid_time'] = pd.to_datetime(df['valid_time'])

df["date"] = df['valid_time'].dt.date
df['time'] = df['valid_time'].dt.time

#===========================================================
# 3. SIMPAN KE TXT 
#===========================================================
df.to_csv("datapendukung.txt", sep="\t", index=False)

#===========================================================
# 4. PANJANG GELOMBANG (µm)
#===========================================================
wavelengths = np.array([0.469, 0.550, 0.670, 0.865, 1.240])
ln_lambda = np.log(wavelengths) 

#===========================================================
# 5. FUNGSI HITUNG α & β
#===========================================================
def hitung_angstrom_multi(aod):
    ln_tau = np.log(aod)

    slope, intercept, *_ = linregress(ln_lambda, ln_tau)

    alpha = -slope          # α = - slope
    beta = np.exp(intercept)  # β = exp(intercept)

    return alpha, beta 

#===========================================================
# 6. HITUNG PER 3 JAM
#===========================================================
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
    
#===========================================================
# 7. SIMPAN HASIL
#===========================================================
df["α"] = alpha_list
df["β"] = beta_list

# ==================================
# 8. SIMPAN HASIL
# ==================================
df_harian = (
    df
    .groupby(["date", "latitude", "longitude"], as_index=False)
    .agg({
        "t2m": "mean",
        "d2m": "mean",
        "sp": "mean",
        "aod469": "mean",
        "aod550": "mean",
        "aod670": "mean",
        "aod865": "mean",
        "aod1240": "mean",
        "α": "mean",
        "β": "mean",
        "tc_hno3": "mean",
        "tcno2": "mean",
        "tc_no": "mean",
        "gtco3": "mean",
        "tcwv": "mean",
    })
)

# Buang kolom variabel yang tidak digunakan
df_harian = df_harian.drop(columns=[
    "aod469",   
    "aod670",
    "aod865",
    "aod1240",
    "tc_hno3",
    "tc_no",
    "gtco3"
    ])

# URUTKAN DATA
df_harian = df_harian.sort_values(
    by=["date", "latitude", "longitude"],
    ascending=[True, False, True]
)

#===========================================================
# 9. SIMPAN HASIL
#===========================================================
df_harian.to_csv("datapendukung.txt", sep="\t", index=False)

print("✔ Berhasil! File berhasil dibuat loh yaa😹")