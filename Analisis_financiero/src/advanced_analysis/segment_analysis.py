import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn  as sns

def analisis_por_segmento(datos):

    datos_limpios = pd.read_csv(datos).copy()
    """
    Analiza ventas, beneficios y márgenes por segmento.
    """
    # Agrupar datos por segmento
    segmento_df = datos_limpios.groupby('segment').agg({
        'sales': 'sum',
        'profit': 'sum',
        'units_sold': 'sum'
    }).reset_index()

    # Calcular margen promedio (%) y ticket promedio
    segmento_df['margen_%'] = (segmento_df['profit'] / segmento_df['sales']) * 100
    segmento_df['ticket_promedio'] = segmento_df['sales'] / segmento_df['units_sold']

    # --- Visualización: Ventas vs Beneficio ---
    plt.figure(figsize=(10, 5))
    sns.barplot(x='segment', y='sales', data=segmento_df, color='#4c72b0', label='Ventas')
    sns.barplot(x='segment', y='profit', data=segmento_df, color='#55a868', label='Beneficio')

    plt.title('Ventas y Beneficios Totales por Segmento')
    plt.ylabel('Valor Monetario Total')
    plt.xlabel('Segmento')
    plt.legend()
    plt.tight_layout()
    plt.show()

    # --- Visualización: Margen promedio ---
    plt.figure(figsize=(8, 4))
    sns.barplot(x='segment', y='margen_%', data=segmento_df, palette='coolwarm')
    plt.title('Margen Promedio (%) por Segmento')
    plt.ylabel('Margen (%)')
    plt.xlabel('Segmento')
    plt.tight_layout()
    plt.show()

    return segmento_df

datos_limpios = r'Data\Datos_limpios\datos_financieros_limpios.csv'
segmento_df = analisis_por_segmento(datos_limpios)