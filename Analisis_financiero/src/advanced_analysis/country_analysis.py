import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn  as sns

def analisis_por_pais(datos):

    datos_limpios = pd.read_csv(datos).copy()
    """
    Analiza ventas, beneficios y participación de mercado por país.
    """
    pais_df = datos_limpios.groupby('country').agg({
        'sales': 'sum',
        'profit': 'sum'
    }).reset_index()

    # Calcular participación sobre el total global
    total_ventas = pais_df['sales'].sum()
    pais_df['participacion_%'] = (pais_df['sales'] / total_ventas) * 100

    # Identificar los 3 mejores y 3 peores países
    top3 = pais_df.sort_values('profit', ascending=False).head(3)
    bottom3 = pais_df.sort_values('profit', ascending=True).head(3)

    # --- Visualización: Ventas y Beneficio ---
    plt.figure(figsize=(12, 6))
    pais_df = pais_df.sort_values('sales', ascending=False)
    sns.barplot(x='country', y='sales', data=pais_df, color='#4c72b0', label='Ventas')
    sns.barplot(x='country', y='profit', data=pais_df, color='#55a868', label='Beneficio')

    plt.title('Ventas y Beneficio Total por País')
    plt.ylabel('Valor Monetario Total')
    plt.xlabel('País')
    plt.xticks(rotation=45, ha='right')
    plt.legend()
    plt.tight_layout()
    plt.show()

    return pais_df, top3, bottom3

datos_limpios = r'Data\Datos_limpios\datos_financieros_limpios.csv'
pais_df, top3, bottom3 = analisis_por_pais(datos_limpios)
