import xarray as xr
import glob

# Data yang akan digabungkan
files = sorted(glob.glob("datasetghi1th2*"))

print("File yang digabungkan :")
for f in files:
    print(f)

ds = xr.open_mfdataset(
    files,
    combine="by_coords"
)

# Simpan hasil penggabungan
ds.to_netcdf("datasetghi3th.nc")

print("Data berhasil digabungkan")
