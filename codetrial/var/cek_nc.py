import xarray as xr

ds = xr.open_dataset("data.nc")
df = ds.to_dataframe().reset_index()

print(df.columns)
