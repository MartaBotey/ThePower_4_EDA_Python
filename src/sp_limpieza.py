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
        cols (list[str] | None): Nombres de las columnas a procesar. Si es None, se usa ['age'].

    Returns:
        None
    """
    if cols is None:
        cols = ['age']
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


COLS_NUM_BOOL = ['default', 'housing', 'loan']
MAPA_NUM_BOOL = {1: True, 0: False}

def conv_bool(df, cols=None, mapa=None):
    """Convierte columnas a tipo booleano nullable ('boolean') conservando nulos (<NA>).

    Parameters:
        df (pd.DataFrame): DataFrame a modificar.
        cols (list[str] | None): Columnas a convertir. Si es None, se usa `COLS_NUM_BOOL`.
        mapa (dict | None): Diccionario de mapeo hacia True/False. Si es None, se usa `MAPA_NUM_BOOL`.
        limpiar_texto (bool): Si es `True`, limpia texto antes de mapear. Por defecto `False`.

    Returns:
        None
    """
    if cols is None:
        cols = COLS_NUM_BOOL
    if mapa is None:
        mapa = MAPA_NUM_BOOL

    for col in cols:
        if col in df.columns:
            df[col] = df[col].map(mapa).astype("boolean")

def add_converted_columns(df, bool_cols=('default', 'housing', 'loan'), yesno_col='y', new_bool_col='y_bool'):
    """
    Crea columnas nuevas a partir de columnas booleanas y de la columna objetivo.

    Mapea los valores True/False de las columnas indicadas a "yes"/"no" en nuevas
    columnas con el sufijo "_num" (conservando los valores <NA>), y convierte la
    columna "y" (ya en minúsculas) a booleano en una nueva columna.

    Argumentos:
        df: DataFrame en el que se añadirán las nuevas columnas.
        bool_cols: Columnas booleanas a convertir a "yes"/"no". Por defecto
            ("default", "housing", "loan").
        yesno_col: Columna con valores "yes"/"no" en minúsculas. Por defecto "y".
        new_bool_col: Nombre de la nueva columna booleana. Por defecto "y_bool".

    Returns:
        None
    """
# Creamos default_num, housing_num y loan_num manteniendo los valores <NA>
    for col in bool_cols:
        df[f"{col}_num"] = df[col].map({True: "yes", False: "no"}).astype("string")

    # Convertimos y a_bool
    df[new_bool_col] = df[yesno_col].map({"yes": True, "no": False}).astype("boolean")





#Para que al cargar el csv los valores salgan como se han ajustado:
def cargar_limpios(ruta="../data/processed/data_limpios.csv"):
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
    for col in ["default", "housing", "loan", "y_bool"]:
        if col in df.columns:
            df[col] = df[col].astype("boolean")

    # Restauramos age como entero nullable para mantener los valores faltantes
    if "age" in df.columns:
        df["age"] = df["age"].astype("Int64")

    return df