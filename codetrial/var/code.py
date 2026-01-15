import cdsapi

dataset = "cams-global-reanalysis-eac4"
request = {
    "variable": [
        "surface_pressure",
        "total_aerosol_optical_depth_469nm",
        "total_aerosol_optical_depth_550nm",
        "total_aerosol_optical_depth_670nm",
        "total_aerosol_optical_depth_865nm",
        "total_aerosol_optical_depth_1240nm",
        "total_column_nitric_acid",
        "total_column_nitrogen_dioxide",
        "total_column_nitrogen_monoxide",
        "total_column_ozone",
        "total_column_water_vapour"
    ],
    "date": ["2024-07-01/2024-12-31"],
    "time": [
        "00:00", "03:00", "06:00",
        "09:00", "12:00", "15:00",
        "18:00", "21:00"
    ],
    "data_format": "netcdf_zip",
    "area": [-6.5, 111, -8.8, 114.5]
}

client = cdsapi.Client()
client.retrieve(dataset, request).download()
