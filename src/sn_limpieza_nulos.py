# Tratamiento de datos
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

    return df_nulos   #return final de la funcion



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



def frecuencia_categorias(df, cols):
    """Muestra el recuento de cada valor de las columnas indicadas, incluidos los nulos.

    Parámetros:  df (pd.DataFrame) : DataFrame a analizar
    cols : (list) : Nombres de las columnas a revisar.
    """
    for col in cols:
        print(f'\n{col.upper()}')
        print(df[col].value_counts(dropna=False))



def graficos_categoricas(df):
    """Genera un countplot por cada columna categórica del DataFrame.

    Parámetros:  df (pd.DataFrame) : DataFrame a analizar
    """
    cat_cols = df.select_dtypes(include=['object', 'str']).columns

    if len(cat_cols) == 0:
        print("No hay columnas categóricas.")
        return
    
    # Configurar el tamaño de la figura
    n_cols = 3
    num_cols = len(cat_cols)
    rows = -(-num_cols) // n_cols
    fig, axes = plt.subplots(rows, n_cols, figsize=(15, rows * 5))
    axes = axes.flatten()  # Convertir los ejes a un array de una 1d plano para fácil iteración

    # Generar gráficos para cada columna categórica
    for i, col in enumerate(cat_cols):
        sns.countplot(data=df, x=col, ax=axes[i], hue=col, palette='tab10', legend=False)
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

    Parámetros:  df (pd.DataFrame) : DataFrame a analizar
    """
    num = df.select_dtypes(include='number')
    resumen = num.describe().T #podria ser el df porque solo usa las numericas

    iqr = resumen['75%'] - resumen['25%']
    limite_inf = resumen['25%'] - 1.5 * iqr
    limite_sup = resumen['75%'] + 1.5 * iqr

# Contar outliers por columna, sin los nulos
    n_outliers = {}
    for col in num.columns:
        serie = num[col].dropna()
        n_outliers[col] = ((serie < limite_inf[col]) | (serie > limite_sup[col])).sum()

    resumen['% nulos'] = (num.isnull().mean() * 100).round(2)
    resumen['n outliers'] = pd.Series(n_outliers)
    resumen['% outliers'] = (resumen['n outliers'] / len(df) * 100).round(2)

    display(resumen.round(2))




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



def booleanas_a_texto(df, cols):
    """Convierte columnas booleanas a texto ('si'/'no') y los nulos a 'desconocido'.

    Solo actúa sobre las columnas que siguen siendo de tipo booleano, por lo
    que es seguro ejecutarla más de una vez.

    df : pd.DataFrame : DataFrame a transformar.
    cols : list : Columnas booleanas a convertir.
    """
    for col in cols:
        if str(df[col].dtype) == 'boolean':
            df[col] = df[col].map({True: 'si', False: 'no'}).fillna('desconocido')
