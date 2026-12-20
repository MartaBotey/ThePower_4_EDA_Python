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


def conv_int (df, cols=None):
    """
    Convierte los valores enteros de las columnas indicadas a tipo entero nullable ('Int64').

    Parameters:
        df (pd.DataFrame): DataFrame a modificar.
        cols (list[str] | None): Nombres de las columnas a procesar. Si es None, se usa ['age', 'contact_year', 'contact_month'].

    Returns:
        None
    """
    if cols is None:
        cols =  ['age', 'contact_year', 'contact_month']
    for col in cols:
        if col in df.columns:
            # comprobamos que no hay decimales distintos a 0 antes de convertir
            if (df[col].dropna() % 1 != 0).sum() == 0:
                df[col] = df[col].astype('Int64') #Int64 para conservar valores nulos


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



#Para que al cargar el csv los valores salgan como se han ajustado:
def cargar_limpios(ruta):
    """
    Carga el fichero de datos limpios y restaura los tipos de datos ajustados.

    Lee el CSV transformando la columna de fecha y reasigna los tipos booleanos
    nullable ('boolean') y entero nullable ('Int64') que el formato CSV no
    conserva por sí solo al volver a cargarse.

    Argumentos:
        ruta: Ruta del fichero CSV limpio a cargar. 

    Returns:
        pd.DataFrame: DataFrame cargado con los tipos de datos ajustados.
    """
    #transformamos la columna data
    df = pd.read_csv(ruta, parse_dates=['date', 'dt_customer'])
    
    # Restauramos columnas booleanas conservando nulos
    for col in ['default', 'housing', 'loan', 'y']:
        if col in df.columns:
            df[col] = df[col].astype('boolean')

    # Restauramos age como entero nullable para mantener los valores faltantes
    if 'age' in df.columns:
        df['age'] = df['age'].astype('Int64')

    return df