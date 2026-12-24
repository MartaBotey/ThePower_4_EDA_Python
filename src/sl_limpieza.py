# Tratamiento de datos
import pandas as pd

def minus (df):
    """
    Convierte a minúsculas los valores de todas las columnas categóricas de un DataFrame.

    Recorre cada columna de tipo objeto en el DataFrame y convierte sus valores a minúsculas, facilitando el análisis de datos sin distinción de mayúsculas y minúsculas.

    Parameters:
        df (pd.DataFrame): DataFrame en el cual se procesarán las columnas categóricas.

    Returns:
        None
    """
    for col in df.select_dtypes(include='str').columns:
        df[col] = df[col].str.lower()



def comas (df):
    """
    Reemplaza comas (',') por puntos ('.') en columnas concretas del DataFrame para facilitar su posterior conversión a formato numérico.

    Parameters:
        df (pd.DataFrame): DataFrame a modificar.

    Returns:
        None
    """
    for col in df.select_dtypes(include='str').columns:
        df[col] = df[col].str.replace(',', '.')
        try:
            df[col] = df[col].astype('float64')
        except:
            pass

#modificación de los meses a numero para poder hacer el cambio, no lo reconoce directamente. Tambie podria ser import local para reconocer el español, y luego ralizar el codigo para el cambio, per los modificamos con dicionario de meses.
meses = {'enero': '01', 'febrero': '02', 'marzo': '03', 'abril': '04', 'mayo': '05', 'junio': '06', 'julio': '07', 'agosto': '08', 'septiembre': '09', 'octubre': '10', 'noviembre': '11', 'diciembre': '12'}