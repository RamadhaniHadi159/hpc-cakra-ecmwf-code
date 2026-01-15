import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# ============================
# 1. Load dataset
# ============================
data = pd.read_csv("datasetpendukung_1titik_harian.txt", sep="\t")

# ============================
# 2. Pilih parameter untuk korelasi
# ============================
params = ["t2m", "d2m", "aod_mean","tcwv"]
df = data[params]

# ============================
# 3. Hitung correlation matrix
# ============================
correlation_matrix = df.corr()

# ============================
# 4. Plot heatmap
# ============================
plt.figure(figsize=(10, 8))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    linewidths=0.5,
    square=True
)

plt.title("Correlation Heatmap")
plt.show()

plt.savefig("grafik_correlation_matrix_parameter.png", dpi=300)
plt.show()