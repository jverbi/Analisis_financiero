import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def analisis_relaciones(datos_limpios):
    """
    Analiza las relaciones entre descuentos, precios, ventas y beneficios.
    Incluye correlaciones, elasticidad de precio y efecto del descuento en el margen.
    """
    dataset = pd.read_csv(datos_limpios)

    datos = dataset.copy()

    # ---  Limpieza básica ---
    datos = datos.dropna(subset=['sales', 'profit', 'sale_price', 'units_sold'])
    datos['discounts'] = datos['discounts'].fillna(0)

    # ---  Correlaciones principales ---
    corr_discounts_profit = datos['discounts'].corr(datos['profit'])
    corr_price_units = datos['sale_price'].corr(datos['units_sold'])

    print(" CORRELACIONES CLAVE:")
    print(f"• Discounts vs Profit: {corr_discounts_profit:.3f}")
    print(f"• Sale Price vs Units Sold: {corr_price_units:.3f}")

    # ---  Visualización: Discounts vs Profit ---
    plt.figure(figsize=(8,5))
    sns.regplot(x='discounts', y='profit', data=datos, scatter_kws={'alpha':0.5})
    plt.title('Relación entre Descuentos y Beneficio')
    plt.xlabel('Descuentos aplicados')
    plt.ylabel('Beneficio')
    plt.tight_layout()
    plt.show()

    # ---  Visualización: Sale Price vs Units Sold ---
    plt.figure(figsize=(8,5))
    sns.regplot(x='sale_price', y='units_sold', data=datos, scatter_kws={'alpha':0.5}, color='#ff7f0e')
    plt.title('Relación entre Precio de Venta y Unidades Vendidas')
    plt.xlabel('Precio de Venta')
    plt.ylabel('Unidades Vendidas')
    plt.tight_layout()
    plt.show()

    # ---  Elasticidad aproximada del precio ---
    datos['log_sales'] = np.log(datos['sales'].replace(0, np.nan))
    datos['log_price'] = np.log(datos['sale_price'].replace(0, np.nan))

    # Eliminamos filas no válidas
    datos_elast = datos.dropna(subset=['log_sales', 'log_price'])

    # Estimación de elasticidad (pendiente de regresión log-log)
    slope, intercept = np.polyfit(datos_elast['log_price'], datos_elast['log_sales'], 1)
    elasticidad = slope

    print(f"\n Elasticidad precio-venta estimada: {elasticidad:.2f}")

    plt.figure(figsize=(8,5))
    sns.regplot(x='log_price', y='log_sales', data=datos_elast, color='#2ca02c')
    plt.title('Elasticidad Precio-Ventas (escala logarítmica)')
    plt.xlabel('log(Precio de Venta)')
    plt.ylabel('log(Ventas Totales)')
    plt.tight_layout()
    plt.show()

    # ---  Margen medio antes y después de descuentos ---
    datos['margen_%'] = (datos['profit'] / datos['sales']) * 100
    datos['tiene_descuento'] = np.where(datos['discounts'] > 0, 'Con descuento', 'Sin descuento')

    margen_df = datos.groupby('tiene_descuento')['margen_%'].mean().reset_index()

    plt.figure(figsize=(6,5))
    sns.barplot(x='tiene_descuento', y='margen_%', data=margen_df, palette='coolwarm')
    plt.title('Margen Promedio con y sin Descuento')
    plt.ylabel('Margen (%)')
    plt.xlabel('')
    plt.tight_layout()
    plt.show()

    print("\n MARGEN PROMEDIO (%):")
    print(margen_df)

    # ---  INSIGHTS PROFESIONALES ---
    print("\n INSIGHTS CLAVE:")

    # Insight 1: Descuentos y beneficio
    if corr_discounts_profit < -0.2:
        print("• Los descuentos tienen una correlación NEGATIVA con el beneficio → reducen el margen y deben usarse con cautela.")
    elif corr_discounts_profit > 0.2:
        print("• Los descuentos parecen IMPULSAR el beneficio → podrían estar estimulando volumen suficiente para compensar el margen.")
    else:
        print("• Los descuentos muestran una relación neutra con el beneficio → su efecto depende del producto o segmento.")

    # Insight 2: Precio y demanda
    if corr_price_units < -0.3:
        print("• Existe una relación inversa clara entre precio y demanda → el mercado es SENSIBLE al precio.")
    elif corr_price_units > 0:
        print("• Relación positiva o nula → precios más altos no reducen significativamente la demanda (posible percepción de valor o producto premium).")

    # Insight 3: Elasticidad
    if elasticidad < -1:
        print(f"• Alta elasticidad ({elasticidad:.2f}) → pequeñas reducciones de precio generan grandes aumentos en ventas.")
    elif -1 <= elasticidad <= 0:
        print(f"• Baja elasticidad ({elasticidad:.2f}) → las ventas son poco sensibles al precio, indicando fortaleza de marca o demanda estable.")

    # Insight 4: Efecto de descuentos en el margen
    margen_sin = margen_df.loc[margen_df['tiene_descuento'] == 'Sin descuento', 'margen_%'].values[0]
    margen_con = margen_df.loc[margen_df['tiene_descuento'] == 'Con descuento', 'margen_%'].values[0]

    if margen_con < margen_sin:
        print(f"• El margen cae de {margen_sin:.1f}% a {margen_con:.1f}% con descuentos → deterioro de rentabilidad.")
    else:
        print(f"• El margen mejora ligeramente con descuentos ({margen_con:.1f}% vs {margen_sin:.1f}%) → estrategia de volumen efectiva.")

    return {
        'corr_discounts_profit': corr_discounts_profit,
        'corr_price_units': corr_price_units,
        'elasticidad': elasticidad,
        'margen_comparativo': margen_df
    }
datos_limpios = r'Data\Datos_limpios\datos_financieros_limpios.csv'
resultados_rel = analisis_relaciones(datos_limpios)