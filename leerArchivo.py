import pandas as pd

url = "https://archive.ics.uci.edu/static/public/186/data.csv"
df = pd.read_csv(url)


print("Primeros registros del dataset:")
print(df.head())


subset = df[df['quality'].isin([5, 6, 7])]

print("Tamaño del nuevo DataFrame:")
print(subset.shape)


print("Conteo por calidad:")
print(subset['quality'].value_counts())