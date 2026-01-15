import pandas as pd

df = pd.read_csv("output_fix.txt", sep="\t")  # atau sep=" " jika spasi

# convert date & time
df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'])

# rata-rata harian
df['date'] = pd.to_datetime(df['date'])
daily = df.groupby('date').mean()

print(daily)
