# Tratamiento de datos
import numpy as np
import pandas as pd

#Visualización
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns


def info_nulos(df):
    """Realiza un análisis exploratorio preliminar de los valores nulos en el dataFrame.
    Este análisis incluye:
    - Variables numéricas y categóricas
    - Información general del DataFrame (tipos de datos, nulos...)
    - Porcentaje de valores nulos, solo de las columnas que tienen nulos
    - Muestra aleatoria de las columnas con nulos

    Parámetros: df (pd.DataFrame) : DataFrame a analizar

    return : (datafreme) : df_nulos
    """
    num_cols = df.select_dtypes(include='number').columns
    cat_cols = df.select_dtypes(include=['object', 'str']).columns

    print("Variables numéricas:\n\n", num_cols)
    print("\nVariables categóricas:\n\n", cat_cols)
    
    print('----------------------')
    print ('INFO')
    df.info()

    print('\n----------------------')
    print('NULOS POR COLUMNA (solo columnas con nulos)')
    resumen_nulos = pd.DataFrame({
        'n nulos': df.isnull().sum(),
        '% nulos': (df.isnull().mean() * 100).round(2)
    })
    resumen_nulos = resumen_nulos[resumen_nulos['n nulos'] > 0].sort_values('% nulos', ascending=False)

    df_nulos = df.loc[:, df.isnull().any()]

    if resumen_nulos.empty:
        print("No hay columnas con valores nulos.")
        return df_nulos

    display(resumen_nulos)
    print('\n----------------------')
    print('MUESTRA DE LAS COLUMNAS CON NULOS')
    display(df_nulos.sample(3))



def nulos_categoricas(df):
    """Muestra el porcentaje de cada valor (nulos incluidos) en las
    columnas categóricas que tienen valores nulos.

    Parámetros:  df (pd.DataFrame) : DataFrame a analizar

    """
    cat_cols = df.select_dtypes(include=['object', 'str']).columns
    cat_con_nulos = [c for c in cat_cols if df[c].isna().any()]

    if not cat_con_nulos:
        print("No hay columnas categóricas con nulos.")
        return

    for col in cat_con_nulos:
        print(f"\n----------------- COLUMNA '{col}' ------------------\n")
        display((df[col].value_counts(dropna=False, normalize=True) * 100).round(2))



def graficos_categoricas(df, incluir_nulos=True, etiqueta_nulo='SIN_DATO'):
    """Genera un countplot por cada columna categórica del DataFrame.

    Parámetros: 
    df (pd.DataFrame) : DataFrame a analizar
    incluir_nulos (bool) : Si es True, muestra una barra para los nulos en el gráfico
    etiqueta_nulo (str) : Etiqueta temporal usada solo para visualizar nulos
    """
    cat_cols = df.select_dtypes(include=['object', 'str']).columns
    cat_con_nulos = [c for c in cat_cols if df[c].isna().any()]

    if len(cat_con_nulos) == 0:
        print("No hay columnas categóricas.")
        return

    #configurar datos NA en el grafico
    df_plot = df[cat_con_nulos].copy()
    if incluir_nulos:
        for col in cat_con_nulos:
            if pd.api.types.is_categorical_dtype(df_plot[col]):
                if etiqueta_nulo not in df_plot[col].cat.categories:
                    df_plot[col] = df_plot[col].cat.add_categories([etiqueta_nulo])
            df_plot[col] = df_plot[col].fillna(etiqueta_nulo)

    # Configurar el tamaño de la figura
    n_cols = 3
    num_cols = len(cat_con_nulos)
    rows = -(-num_cols) // n_cols
    fig, axes = plt.subplots(rows, n_cols, figsize=(15, rows * 5))
    axes = axes.flatten()  # Convertir los ejes a un array de una 1d plano para fácil iteración

    # Generar gráficos para cada columna categórica
    for i, col in enumerate(cat_con_nulos):
        sns.countplot(data=df_plot, x=col, ax=axes[i], hue=col, palette='tab10', legend=False)
        axes[i].set_title(f'Distribución de {col}')
        axes[i].set_xlabel(col)
        axes[i].set_ylabel('Frecuencia')
        axes[i].tick_params(axis='x', rotation=90)  # Rotar etiquetas si es necesario

    # Eliminar ejes sobrantes si hay menos columnas que subploats
    for j in range(i+1, len(axes)):
        fig.delaxes(axes[j])

    # Ajustar diseño
    plt.tight_layout()
    plt.show()



def resumen_numericas(df):
    """Resumen de las columnas numéricas: describe() más % de nulos y outliers (criterio IQR).
    Notas:
        - `% outliers` se calcula sobre el total de filas del DataFrame (`len(df)`),
        incluyendo posibles nulos en la columna.
        - Las variables binarias o con `nunique() <= 2` quedan en `NaN` en
        `n outliers` y `% outliers`.
        Parámetros:  df (pd.DataFrame) : DataFrame a analizar
    """
    num = df.select_dtypes(include='number')
    resumen = num.describe().T #podria ser el df porque solo usa las numericas

    iqr = resumen['75%'] - resumen['25%']
    limite_inf = resumen['25%'] - 1.5 * iqr
    limite_sup = resumen['75%'] + 1.5 * iqr

    binarias = {c for c in num.columns if num[c].dropna().nunique() <= 2}

# Contar outliers por columna, sin los nulos
    n_outliers = {}
    for col in num.columns:
        if col in binarias:
            n_outliers[col] = np.nan
        else:
            serie = num[col].dropna()
            n_outliers[col] = ((serie < limite_inf[col]) | (serie > limite_sup[col])).sum()

    resumen['% nulos'] = (num.isnull().mean() * 100).round(2)
    resumen['n outliers'] = pd.Series(n_outliers)  #% sobre el total de filas del DataFrame
    resumen['% outliers'] = (resumen['n outliers'] / len(df) * 100).round(2)

#binarias con valor nan en las dos columnas de outliers
    resumen.loc[list(binarias), ['n outliers', '% outliers']] = float('nan')
    display(resumen.round(2))



def nulos_numericas(df: pd.DataFrame, mostrar: bool = True):
    """Calcula y muestra un resumen de las columnas numéricas con valores nulos.

    Este análisis incluye:
    - Número total de valores nulos por columna numérica (solo columnas con nulos)
    - Porcentaje de valores nulos ordenado de mayor a menor
    - Subconjunto del DataFrame únicamente con las columnas numéricas que tienen nulos

    Parámetros:
        df (pd.DataFrame) : DataFrame a analizar
        mostrar (bool) : Si es True, imprime el título y muestra la tabla resumen
    """
    df_num = df.select_dtypes(include='number')

    resumen_nulos = (
        pd.DataFrame({
            'n nulos': df_num.isna().sum(),
            '% nulos': (df_num.isna().mean() * 100).round(2),
        })
        .query('`n nulos` > 0')
        .sort_values('% nulos', ascending=False)
    )
    df_num_nulos = df_num.loc[:, df_num.isna().any()]

    if mostrar:
        print('NULOS POR COLUMNA NUMÉRICA (solo columnas con nulos)')
        if resumen_nulos.empty:
            print('No hay columnas numéricas con valores nulos.')
        else:
            display(resumen_nulos)



def subplot_col_num(dataframe):
   """ Genera un histograma y un boxplot por cada columna numérica del DataFrame.

    Permite revisar visualmente la distribución, asimetría y posibles outliers
    de todas las variables numéricas en una sola cuadrícula.

    Args:
        dataframe (pd.DataFrame): DataFrame del que se seleccionarán las columnas numéricas.
        """
    # Seleccionar columnas numericas
   col_num = dataframe.select_dtypes(include=['number']).columns
   num_graph = len(col_num)

   if num_graph ==0:
      return 'No hay columnas numéricas en el DataFrame.'
   
   fig, axes = plt.subplots(num_graph, 2, figsize=(15, num_graph* 5))
    
   for i, col in enumerate(col_num):
    # Generar histograma   
        sns.histplot(data=dataframe, x=col, ax=axes[i, 0], bins=200)
        axes[i,0].set_title(f'Distribución de {col}')
        axes[i, 0].set_xlabel(col)
        axes[i, 0].set_ylabel('Frecuencia')
        
    # Generar boxplot
        sns.boxplot(data=dataframe, x=col, ax=axes[i,1])
        axes[i,1].set_title(f'Boxplot de {col}')

    # Ajustar diseño
   plt.tight_layout()
   plt.show()
    
    

def frecuencia_categorias(df, cols):
    """Muestra el recuento de cada valor de las columnas indicadas, incluidos los nulos.

    Parámetros:  df (pd.DataFrame) : DataFrame a analizar
    cols : (list) : Nombres de las columnas a revisar.
    """
    for col in cols:
        print(f'\n{col.upper()}')
        print(df[col].value_counts(dropna=False))



def tabla_conversion_categorias(df, cols, target='y'):
    """Muestra la tasa de conversión y el número de registros de cada categoría.
    Para cada columna calcula la media de `target` (la tasa de conversión) y el
    recuento de cada valor. Los nulos se muestran como la categoría `desconocido`.
    Funciona tanto con columnas booleanas como con columnas de texto.

    Parámetros:
    df : pd.DataFrame : DataFrame a analizar.
    cols : list:  Columnas categóricas (o booleanas) a revisar.
    target : str, opcional :  Columna binaria (0/1) cuya media es la tasa de conversión. Por defecto 'y'.
    """
    for col in cols:
        etiquetas = (df[col].astype('object')
                            .replace({True: 'si', False: 'no'})
                            .fillna('desconocido'))
        print(f'\n{col.upper()}')
        display(df.groupby(etiquetas)[target].agg(['mean', 'count']).round(3))



def bool_a_texto(df, cols):
    """Convierte columnas binarias a texto ('si'/'no') y los nulos a 'desconocido'.
    Funciona con columnas booleanas y con columnas numéricas (1.0 / 0.0 / NaN).
    Solo actúa sobre las columnas que todavía no son texto, por lo que es seguro
    ejecutarla más de una vez. Modifica el DataFrame original.

    Parámetros:
    df : pd.DataFrame: DataFrame a transformar.
    cols : list: Columnas binarias a convertir.
    """
    for col in cols:
        if pd.api.types.is_numeric_dtype(df[col]):
            es_si = df[col].eq(1).fillna(False).astype(bool)
            es_no = df[col].eq(0).fillna(False).astype(bool)
            df[col] = np.select([es_si, es_no], ['si', 'no'], default='desconocido')
