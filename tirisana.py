import pandas as pd


SOURCE = "dati/ai4i2020.csv"
OUTPUT = "tirs.csv"

df = pd.read_csv(SOURCE)
initial_rows = len(df)
print(f"Sākuma rindu skaits: {initial_rows}")

# Šos skaitliskos/teksta identifikatorus šajos datos jāizmet, jo tie unikāli atšķir ierakstus un neveicina atteices iemesla prognozēšanu.
df = df.drop(columns=["UDI", "Product ID"])

# Šīs kolonnas ir atteices veida marķieri, kas tieši atklāj prognozējamo iekārtas atteices faktu, tāpēc to atstāšana būtu datu noplūde.
df = df.drop(columns=["TWF", "HDF", "PWF", "OSF", "RNF"])

# Šajos datos trūkstošo vērtību rindiņas varētu izkropļot modeli, tāpēc tās pilnībā izmetam, nemainot oriģinālo failu.
df = df.dropna()

# Dublikāti šajā ierīču ražošanas kopā varētu attēlot vairākas identiskas ieraksta kopijas, tāpēc tos atstājam tikai vienu reizi.
df = df.drop_duplicates()

df.to_csv(OUTPUT, index=False)
print(f"Pēc sagatavošanas rindu skaits: {len(df)}")
