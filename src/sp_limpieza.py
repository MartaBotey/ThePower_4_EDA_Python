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
        cols (list[str] | None): Nombres de las columnas a procesar. Si es None, se usa ['age', 'default', 'housing', 'loan'].

    Returns:
        None
    """
    if cols is None:
        cols = ['age', 'default', 'housing', 'loan']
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


MAPA_SINO = {1: "yes", 0: "no"}
MAPA_BINARIO = {"yes": 1, "no": 0}

def crear_mapear_columnas (df, cols=None, mapa=None, sufijo="_str", tipo="string", limpiar_texto=False):
    """
    Crea columnas nuevas mapeando valores mediante un diccionario y asignando un tipo de dato.

    Recorre las columnas indicadas si existen en el DataFrame, limpia el texto (sin mayúsculas ni espacios extremos), aplica el mapeo y guarda el resultado  en una columna nueva con el sufijo especificado.

    Parameters:
        df (pd.DataFrame): DataFrame en el que se crearán las nuevas columnas.
        cols (list[str] | None): Nombres de las columnas a mapear. Si es None, se usa ["default", "housing", "loan"].
        mapa (dict | None): Diccionario de correspondencia para `.map(...)`. Si es None, se usa `MAPA_SINO`.
        sufijo (str): Texto añadido al nombre original para nombrar la nueva columna. Por defecto `"_str"`.
        tipo (str): Tipo de dato final (`dtype`) al que se convierte la nueva columna. Por defecto `"string"`.
        limpiar_texto (bool): Si es `True`, convierte a `"string"`, quita espacios en los extremos y pasa a minúsculas antes de mapear. Por defecto `False`.

    Returns:
        None
    """
    if cols is None:
        cols = ["default", "housing", "loan"]
    if mapa is None:
        mapa = MAPA_SINO

    for col in cols:
        if col in df.columns:
            serie = df[col]
            if limpiar_texto:
                serie = serie.astype("string").str.strip().str.lower()
            df[f"{col}{sufijo}"] = serie.map(mapa).astype(tipo)