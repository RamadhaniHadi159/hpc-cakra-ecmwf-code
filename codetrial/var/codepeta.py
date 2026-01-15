import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import cartopy.crs as ccrs
import cartopy.feature as cfeature

def plot_indonesia_map_style(
    file_path="/media/Data-mahasiswa/adi/ecmwf/data/era5_daily_2020_2024.parquet",
    variable="tp_mm",
    lat_min=-11.0,
    lat_max=6.5,
    lon_min=95.0,
    lon_max=141.0,
    date_agg="mean",
):

    print(f"[INFO] Membaca file parquet: {file_path}")
    base_cols = ["valid_time", "latitude", "longitude", "tp", "t2m", "d2m", "u10", "v10", "msl", "tcwv"]
    df = pd.read_parquet(file_path, engine="pyarrow", columns=base_cols)

    # Filter area
    df = df.query("@lat_min <= latitude <= @lat_max and @lon_min <= longitude <= @lon_max")
    df["valid_time"] = pd.to_datetime(df["valid_time"])
    df["date"] = df["valid_time"].dt.floor("D")

    # Variabel turunan
    df["tp_mm"] = df["tp"] * 1000.0
    df["t2m_c"] = df["t2m"] - 273.15
    df["d2m_c"] = df["d2m"] - 273.15
    df["wind10"] = np.sqrt(df["u10"] ** 2 + df["v10"] ** 2)

    if variable not in df.columns:
        raise ValueError(f"Variabel '{variable}' tidak ditemukan di dataset!")

    # Agregasi spasial
    if date_agg == "mean":
        grid = df.groupby(["latitude", "longitude"])[variable].mean().reset_index()
    elif date_agg == "sum":
        grid = df.groupby(["latitude", "longitude"])[variable].sum().reset_index()
    else:
        grid = df.groupby(["latitude", "longitude"])[variable].max().reset_index()

    # Buat grid 2D
    lats = np.sort(grid["latitude"].unique())
    lons = np.sort(grid["longitude"].unique())
    data_2d = grid.pivot(index="latitude", columns="longitude", values=variable)
    data_2d = data_2d.sort_index(ascending=False)

    # === Plot ===
    fig = plt.figure(figsize=(11, 4))
    ax = plt.axes(projection=ccrs.PlateCarree())
    ax.set_extent([lon_min, lon_max, lat_min, lat_max], crs=ccrs.PlateCarree())

    # Warna diverging biru–merah (mirip NCAR)
    cmap = plt.cm.coolwarm
    vmin = np.nanpercentile(data_2d, 1)
    vmax = np.nanpercentile(data_2d, 99)
    norm = mcolors.Normalize(vmin=vmin, vmax=vmax)

    # Kontur berisi warna lembut
    mesh = ax.pcolormesh(
        lons, lats, data_2d.values,
        cmap=cmap, norm=norm,
        shading="auto", transform=ccrs.PlateCarree()
    )

    # Garis pantai, batas negara
    ax.add_feature(cfeature.COASTLINE.with_scale('50m'), linewidth=0.6)
    ax.add_feature(cfeature.BORDERS.with_scale('50m'), linestyle=":", linewidth=0.5)
    ax.add_feature(cfeature.LAND.with_scale('50m'), facecolor="lightgray", alpha=0.2)

    # Grid latitude-longitude
    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray', alpha=0.6, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    # === Judul dan label ===
    plt.title(f"{variable.upper()} over Indonesia ({date_agg})", fontsize=14, weight='bold', pad=15)
    ax.text(lon_max - 1.5, lat_max - 1.5, "unit", ha='right', va='top', fontsize=10)

    # === Colorbar horizontal di bawah ===
    cbar = plt.colorbar(mesh, orientation='horizontal', pad=0.08, fraction=0.05, aspect=40)
    cbar.set_label(f"{variable} (mean)", fontsize=11)
    cbar.ax.tick_params(labelsize=9)

    # Simpan hasil
    plt.tight_layout()
    output_file = f"peta_{variable}_climate_style.png"
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[DONE] Gaya peta disimpan ke: {output_file}")


if __name__ == "__main__":
    plot_indonesia_map_style(
        file_path="/media/Data-mahasiswa/adi/ecmwf/data/era5_daily_2020_2024.parquet",
        variable="tp_mm", 
        date_agg="mean",
    )