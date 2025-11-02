import pandas as pd

def Analisis_descriptivo(datos):
  
  # Total de ventas y ganancias totales
  total_venta = datos['sales'].sum()
  total_ganancias = datos['profit'].sum()

  #Media, mediana y desviación estándar de precios, ventas y márgenes.
  analisis_pais = datos_limpios.groupby('country').agg(
     
    # Metricas para precios
    precio_medio=('sale_price','mean'),
    precio_mediana=('sale_price','median'),
    Desv_precios=('sale_price','std'),

    # Métricas para Ventas (Sales)
    Ventas_Media=('sales', 'mean'),
    Ventas_Mediana=('sales', 'median'),
    Desv_ventas=('sales', 'std'),
    
    # Métricas para Ganancias (Profit)
    Ganancias_Media=('profit', 'mean'),
    Ganancias_Mediana=('profit', 'median'),
    Desv_ganancias=('profit', 'std')
).round(2)

  # Conteo de productos, países y segmentos.
  conteo_productos = datos['product'].nunique()
  conteo_paises = datos['country'].nunique()
  conteo_segmentos = datos['segment'].nunique()

  # Ranking de los 5 productos más vendidos y los más rentables.
  productos_mas_vendidos = datos.groupby('product')[['sales', 'profit']].sum().nlargest(5, 'sales')

  return {
    'Total de ventas': total_venta,
    'Total de ganancias': total_ganancias,
    'Total de productos': conteo_productos,
    'Total de paises': conteo_paises,
    'total de segmentos': conteo_segmentos,
    'Productos mas vendidos': productos_mas_vendidos,
    'Analisis completo por pais': analisis_pais
  }

datos_limpios = pd.read_csv(r'C:\Users\User\Documents\proyectos_data\Analisis_financiero\Data\Datos_limpios\datos_financieros_limpios.csv')
analisis_descriptivo = Analisis_descriptivo(datos_limpios)

for clave, valor in analisis_descriptivo.items():
    print(f"\n### {clave}:\n")
    
    if isinstance(valor, pd.DataFrame):
        # CAMBIO CLAVE: Usar floatfmt para forzar el formato decimal
        # ",.2f" = separador de miles (,) y dos decimales (.2f)
        print(valor.to_markdown(floatfmt=",.2f"))
    
    else:
        # Formatear números grandes si es un número (para los totales)
        if isinstance(valor, (int, float)):
          
             print(f"{valor:,.2f}")
        else:
            print(valor)
