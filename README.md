# Dashboard de Delitos en CABA

Este proyecto visualiza datos de delitos denunciados en la Ciudad Autónoma de Buenos Aires (CABA) durante el año 2016. El dashboard combina múltiples gráficos interactivos para analizar la distribución temporal, geográfica y por tipo de delito.

## Características

- **Delitos por mes**: gráfico de líneas que muestra la evolución de denuncias a lo largo del año.  
- **Top 10 tipos de delito**: gráfico de barras con los delitos más frecuentes.  
- **Mapa de denuncias**: gráfico interactivo de tipo `scatter_mapbox`, con filtro por tipo de delito.  
- **Delitos por comuna**: gráfico de anillo (`pie`) que permite filtrar por comuna desde la leyenda.  
- **Interactividad**: los filtros en las leyendas permiten ocultar o mostrar categorías directamente en los gráficos.

## Tecnologías utilizadas

- Python
- [Plotly](https://plotly.com/python/) para visualización interactiva  
- [Pandas](https://pandas.pydata.org/) para manipulación de datos  
- Google Colab o Jupyter Notebook para ejecución interactiva
- MongoDB en Atlas como DB principal
- Github

## Instalación

Si querés ejecutar el notebook localmente, asegurate de instalar las dependencias:

    pip install plotly pandas pymongo

## Uso

1. Ejecutar el notebook para generar los gráficos interactivos.  

2. Interactuar con los filtros:  
   - Hacer clic sobre los tipos de delito en la leyenda del mapa para ocultar/mostrar categorías.  
   - Hacer clic sobre las comunas en el gráfico de anillo para filtrar visualmente.  

## Estructura de gráficos

- **Fila 1, columna 1**: Delitos por mes (línea)  
- **Fila 1, columna 2**: Top 10 tipos de delito (barra)  
- **Fila 2, columna 1**: Mapa de denuncias (scatter_mapbox)  
- **Fila 2, columna 2**: Delitos por comuna (anillo)

## Créditos

Desarrollado por Cristian Percivati. Basado en datos abiertos de la Ciudad Autónoma de Buenos Aires (2016).
