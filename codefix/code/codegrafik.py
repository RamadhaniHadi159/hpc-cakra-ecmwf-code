import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# ==============
# Membaca Data
# ==============
df = pd.read_csv("datasetghi1th_1titik_harian.txt", sep="\t")
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month

# ==================
# Memilih Variabel
# ==================
var = "ssrd_wm2"
var_sd = "ssrd_sd"

# Menyeting Manual Sumbu Y
ymin = -200
ymax = 750

# Definisi Periode
periode = {
     "Jan-Mar": [1, 2, 3],
     "Apr-Jun": [4, 5, 6],
     "Jul_Sep": [7, 8, 9],
     "Okt_Des": [10, 11, 12],
}

# ======
# Plot
# ======
fig, axes = plt.subplots(2, 2, figsize=(14, 8), sharey=True)
axes = axes.flatten()

for ax, (judul, bulan) in zip(axes, periode.items()):
    df_p = df[df["month"].isin(bulan)].copy()

    # Mean
    ax.plot(
        df["date"],
        df[var],
        marker="o",
        markersize=3.0,
        linewidth=1.0,
        color="orange",
        label="GHI Harian"
    )

    # Eror Bar
    ax.errorbar(
        df["date"],
        df[var],
        yerr=df[var_sd],
        fmt="none", # marker tidak ada
        ecolor="gray",
        elinewidth=0.5,
        capsize=2.0,
        alpha=0.7
    )

    # Batas Sumbu X
    pad_days = 5

    xmin = df_p["date"].min() - pd.Timedelta(days=pad_days)
    xmax = df_p["date"].max() + pd.Timedelta(days=pad_days)
    ax.set_xlim(xmin, xmax)

    # Format Waktu
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))

    # Spasi Data dengan Garis Margin
    ax.margins(x=0.05)

    # Format Sumbu Y Manual
    ax.set_ylim(ymin, ymax)

    ax.set_title(judul)
    ax.grid(True, linestyle="--", alpha=0.3)

    # Jarak Label
    ax.tick_params(axis="x", pad=8)
    ax.tick_params(axis="y", pad=6)

# =======
# Label
# =======
fig.suptitle("Total Global Horizontal Irrediance (GHI) Periode 3 Bulan 2024", fontsize=14)
fig.text(0.5, 0.04, "Bulan", ha="center")
fig.text(0.04, 0.5, "GHI (Watt/m²)", va="center", rotation="vertical")

# Spasi Antara Subplot
plt.subplots_adjust(
    left=0.08,
    right=0.98,
    top=0.90,
    bottom=0.10,
    wspace=0.15,
    hspace=0.25
)

plt.savefig("grafik_ghi1th3bln_harian2.png", dpi=500)
plt.show()


