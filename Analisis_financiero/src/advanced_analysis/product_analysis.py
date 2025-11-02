import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def analisis_por_producto(datos):

    datos_limpios = pd.read_csv(datos).copy()
    """
    Analiza ventas, descuentos, precios y beneficios por producto.
    """
    prod_df = datos_limpios.groupby('product').agg({
        'sales': 'sum',
        'profit': 'sum',
        'discounts': 'mean',
        'units_sold': 'sum',
        'sale_price': 'mean'
    }).reset_index()

    # Calcular margen y precio promedio
    prod_df['margen_%'] = (prod_df['profit'] / prod_df['sales']) * 100

    # --- Visualización: Top 10 productos ---
    top10 = prod_df.sort_values('sales', ascending=False).head(10)
    plt.figure(figsize=(12, 6))
    sns.barplot(x='product', y='sales', data=top10, color='#4c72b0', label='Ventas')
    sns.barplot(x='product', y='profit', data=top10, color='#55a868', label='Beneficio')
    plt.title('Top 10 Productos: Ventas vs Beneficio')
    plt.ylabel('Valor Monetario Total')
    plt.xlabel('Producto')
    plt.xticks(rotation=45, ha='right')
    plt.legend()
    plt.tight_layout()
    plt.show()

    
    return prod_df

datos_limpios = r'Data\Datos_limpios\datos_financieros_limpios.csv'
prod_df = analisis_por_producto(datos_limpios)
