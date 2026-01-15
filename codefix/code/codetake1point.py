import pandas as pd

# Membaca Dataset
df = pd.read_csv("datasetghi1th24_wm2_clean.txt", sep=r"\s+")

# Menentukan Titik Lat Long Yang Diinginkan
target_lat = -5.0
target_long = 107.0

# Mengambil 1 Titik Saja
df_point = df[
    (df["latitude"] == target_lat) &
    (df["longitude"] == target_long)
]

# Menyimpan Hasil
df_point.to_csv(
    "datasetghi1th_1titik_harian.txt",
    sep="\t",
    index=False
)

print(df_point)
