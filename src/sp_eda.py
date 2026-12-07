# Tratamiento de datos
import pandas as pd

def eda_preliminar (df):
    """ Realiza un análisis exploratorio preliminar del dataFrame dado.
    Este análisis incluye:
    - Muestra aleatoria de 5 filas del DataFrame
    - Dimensiones del DataFrame
    - Información general del DataFrame (tipo de datos, nulos,..)
    - Porcentaje de valors nulos por columna
    - Conteo de filas duplicadas
    - Distribución de valores para columans categóricas

    parameters:
    df (pd.DataFrame) : DataFrame a analizar

    Returns:
    None
    """
    display(df.sample(5)) #muestra de 5 columnas aleatorias

    print('----------------------')
    print('DIMENSIONES')
    print(f'Nuestro conjunto de datos presenta un todal de {df.shape[0]} filas y {df.shape[1]} columnas.')
   
    print('----------------------')
    print ('INFO')
    display(df.info())

    print('----------------------')
    print ('NULOS %')
    display(df.isnull().mean()*100)

    print('----------------------')
    print ('DUPLICADOS')
    print(f'Tenemos un total de {df.duplicated().sum()} duplicados')

    print('----------------------')
    print ('FRECUENCIA CATEGÓRICAS')
    for col in df.select_dtypes(include= str).columns:
        print(df[col].value_counts())
        print('--------')
