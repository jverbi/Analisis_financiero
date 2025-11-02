import pandas as pd
import numpy as np
import os
#from data_connection import datos

def Data_cleaning(datos):
  

    # Copia del dataset original
    datos_copy = datos.copy()

    #  Normalización de nombres de columnas
    datos_copy.columns = (
        datos_copy.columns
        .str.lower()
        .str.strip()
        .str.replace(' ', '_', regex=False)
    )

    #  Columnas numéricas a limpiar
    cols_numericas = [
        'units_sold', 'manufacturing_price', 'sale_price', 'gross_sales',
        'discounts', 'sales', 'cogs', 'profit'
    ]

    #  Eliminar símbolos monetarios o de formato
    for col in cols_numericas:
        if col in datos_copy.columns:
            datos_copy[col] = (
                datos_copy[col]
                .astype(str)
                .str.replace(r'[^0-9\.\-]', '', regex=True)
                .replace('', np.nan)
            )

    #  Convertir a tipo numérico
    datos_copy[cols_numericas] = datos_copy[cols_numericas].apply(pd.to_numeric, errors='coerce')

    #  Redondear unidades vendidas
    if 'units_sold' in datos_copy.columns:
        datos_copy['units_sold'] = datos_copy['units_sold'].round().astype('Int64')

    #  Convertir fecha y crear variables de tiempo
    if 'date' in datos_copy.columns:
        datos_copy['date'] = pd.to_datetime(datos_copy['date'], errors='coerce')
        datos_copy['year'] = datos_copy['date'].dt.year
        datos_copy['month_number'] = datos_copy['date'].dt.month
        datos_copy['month_name'] = datos_copy['date'].dt.month_name()

    #  Rellenar valores faltantes críticos
    datos_copy['discounts'] = datos_copy['discounts'].fillna(0)
    datos_copy['profit'] = datos_copy['profit'].fillna(datos_copy['sales'] - datos_copy['cogs'])
    datos_copy['profit'] = datos_copy['profit'].fillna(0)

    #  Quitar registros sin ventas
    datos_copy = datos_copy[datos_copy['sales'].notna() & (datos_copy['sales'] > 0)]

    #  Resetear índice
    datos_copy = datos_copy.reset_index(drop=True)

    # Guardar los datos limpios
   
    carpeta_destino = 'Data\\Datos_limpios\\'
    nombre_archivo = 'datos_financieros_limpios.csv'
    ruta_completa = carpeta_destino + nombre_archivo

    os.makedirs(carpeta_destino, exist_ok=True)

    datos_copy.to_csv(
    ruta_completa,
    index=False, 
    encoding='utf-8',
    decimal='.'
   )

    print(f" Datos guardados en: {ruta_completa}")


    print(" Limpieza completada:")
    print(f"Filas: {datos_copy.shape[0]}, Columnas: {datos_copy.shape[1]}")
    print(f"Rango de fechas: {datos_copy['date'].min().date()} - {datos_copy['date'].max().date()}")

    return datos_copy
#print(Data_cleaning(datos))