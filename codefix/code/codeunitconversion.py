import pandas as pd

# ===============================
# 1. BACA DATASET
# ===============================
input_file = "datasetghi1th24.txt"  # ganti nama file txt
output_file = "datasetghi1th24_wm2_clean.txt"  # ganti nama file output

# Membaca file txt dengan pemisah spasi
df = pd.read_csv(input_file, sep=r"\s+")

# ===============================
# 2. KONVERSI SATUAN
# ===============================
second_per_hour = 3600
df['ssrd_wm2'] = (df['ssrd'] / second_per_hour).round(3)

# ===============================
# 3. BUANG KOLOM ssrd LAMA
# ===============================
df = df.drop(columns=['ssrd'])

# ===============================
# 4. SIMPAN HASIL KONVERSI
# ===============================
df.to_csv(output_file, sep="\t", index=False)

print("Konnversi Selesai")
print("File Output:", output_file)
print("Kolom ssrd Memiliki Satuan: Watt/m2")
print("Kolom ssrd Lama Dihapus")
