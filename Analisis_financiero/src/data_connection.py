import pandas as pd

path = r'Data\Datos_originales\Financials.csv'

datos = pd.read_csv(path)

print(datos.head(20))
datos.info()
print(datos.describe().round(2))