# =====================================================
#  Proyecto: Análisis Financiero Global
# =====================================================

import os
import pandas as pd
from src.data_cleanup import Data_cleaning
from src.descriptive_analysis import Analisis_descriptivo
from src.advanced_analysis.segment_analysis import analisis_por_segmento
from src.advanced_analysis.country_analysis import analisis_por_pais
from src.advanced_analysis.product_analysis import analisis_por_producto
from src.advanced_analysis.relational_analysis import analisis_relaciones

def main():
    # --- Rutas ---
    raw_path = r"Data\Datos_originales\Financials.csv"
    processed_path = r"Data\Datos_limpios\datos_financieros_limpios.csv"

    # --- Cargar datos ---
    print(f" Cargando datos desde {raw_path}...")
    df = pd.read_csv(raw_path)

    # --- Limpieza ---
    datos_limpios = Data_cleaning(df)
    datos_limpios.to_csv(processed_path, index=False)
    print(f" Datos limpios guardados en {processed_path}")

    # --- Análisis descriptivo ---
    print("\n Ejecutando análisis descriptivo...")
    analisis_descriptivo = Analisis_descriptivo(datos_limpios)

    # --- Análisis por dimensiones ---
    print("\n Segmento:")
    analisis_por_segmento(datos_limpios)

    print("\n País:")
    analisis_por_pais(datos_limpios)

    print("\n Producto:")
    analisis_por_producto(datos_limpios)

    print("\n Relaciones:")
    analisis_relaciones(datos_limpios)

    print("\n Análisis completo. Revisa los gráficos y resultados.")

if __name__ == "__main__":
    main()
