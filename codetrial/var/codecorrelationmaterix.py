import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# ============================
# 1. Load dataset
# ============================
data = pd.read_csv("daily_mean_point.txt", sep="\t")

# ============================
# 2. Pilih parameter untuk korelasi
# ============================
params = ["sp", "tc_hno3", "tcno2", "tc_no", "gtco3", "tcwv", "aod_mean"]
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