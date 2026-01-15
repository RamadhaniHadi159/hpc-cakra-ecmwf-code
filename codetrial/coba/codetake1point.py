import pandas as pd

# Membaca Dataset
df = pd.read_csv("datasetpendukung_average.txt", sep=r"\s+")

# Menentukan Titik Lat Long Yang Diinginkan
target_lat = -5.25
target_long = 110.0

# Mengambil 1 Titik Saja
df_point = df[
    (df["latitude"] == target_lat) &
    (df["longitude"] == target_long)
]

# Menyimpan Hasil
df_point.to_csv(
    "datasetpendukung_1titik_harian.txt",
    sep="\t",
    index=False
)

print(df_point)
