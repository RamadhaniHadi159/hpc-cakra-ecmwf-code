import pandas as pd

# ============================
# 1. Baca file output_fix.txt
# ============================
df = pd.read_csv("output_fix.txt", sep="\t")

# ============================
# 2. Daftar variabel AOD asli
# ============================
aod_vars = ['aod469','aod550','aod670','aod865','aod1240']

# ============================
# 3. Hitung rata-rata AOD
# ============================
df['aod_mean'] = df[aod_vars].mean(axis=1)

# ============================
# 4. Hapus kolom AOD asli
# ============================
df = df.drop(columns=aod_vars)

# ============================
# 5. Simpan file baru
# ============================
df.to_csv("output_fix_mean.txt", sep="\t", index=False)

print("Selesai! File disimpan sebagai output_fix_mean.txt")
