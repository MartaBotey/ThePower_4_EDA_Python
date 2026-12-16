# Tratamiento de datos
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def info_nulos (df):
    """Realiza un análisis exploratorio preliminar de los datos nulso en el dataFrame dado.
    Este análisis incluye:
    - Información general del DataFrame (tipo de datos, nulos,..)
    - Porcentaje de valors nulos por columna

    parameters:
        df (pd.DataFrame) : DataFrame a analizar

    Returns:
        None
    """
    print ('INFO')
    display(df.info())
 
    print('----------------------')
    print ('PORCENTAJE DE NULOS ')
    display(df.isnull().mean()*100)

    return None



def col_categoricas(df, df_nulos):
    """Realiza un análisis exploratori de las columnas categóricas que contienen valores nulos. Omitimos las ultimas 3 columans porque son un duplicado con distinto type..
          Este análisis incluye:
                - Identificación de columans categoricas con nulos
                - Distriución porcentual de sus valores
    """
    col_cat = df_nulos.select_dtypes(include=['object', 'str']).columns[:-3]
    for col in col_cat:
        print(col.upper())
        display(df[col].value_counts()/df.shape[0]*100)
        print('----------------')



def subplot_col_cat(dataframe):
    """ Funcion para generar los graficos de columnas categóricas. se excluien las columnas que se han generado duplicada"""
    cols_excluir = ['default_num', 'housing_num', 'loan_num']
    dataframe = dataframe.drop(columns=cols_excluir, errors='ignore')

    # Seleccionar columnas categóricas
    categorical_cols = dataframe.select_dtypes(include=['object', 'str']).columns

    if len(categorical_cols) == 0:
        return "No hay columnas categóricas en el DataFrame."

    # Configurar el tamaño de la figura
    num_cols = len(categorical_cols)
    rows = (num_cols + 2) // 3  # Calcular filas necesarias para 3 columnas por fila
    fig, axes = plt.subplots(rows, 3, figsize=(15, rows * 5))
    axes = axes.flatten()  # Convertir los ejes a un array de una 1d plano para fácil iteración

    # Generar gráficos para cada columna categórica
    for i, col in enumerate(categorical_cols):
        sns.countplot(data=dataframe, x=col, ax=axes[i], hue=col, palette="tab10", legend=False)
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



def rellenar_desconocido(df, cols=("job", "marital", "education")):
  """Devuelve una copia del DataFrame con 'desconocido' en los nulos para las columnas indicadas."""
  df_filler = df.copy()
  for col in cols:
      df_filler[col] = df_filler[col].fillna("desconocido")
  return df_filler



def subplot_col_num(dataframe):
   """ Genera un histograma y un boxplot por cada columna numérica del DataFrame.

    Permite revisar visualmente la distribución, asimetría y posibles outliers
    de todas las variables numéricas en una sola cuadrícula.

    Args:
        dataframe (pd.DataFrame): DataFrame del que se seleccionarán las columnas numéricas.

    Returns:
        str | None: Mensaje informativo si no hay columnas numéricas; en caso
        contrario, muestra los gráficos y no devuelve ningún objeto.
        """
    # Seleccionar columnas numericas
   col_num = dataframe.select_dtypes(include=['number']).columns
   num_graph = len(col_num)

   if num_graph ==0:
      return "No hay columnas numéricas en el DataFrame."
   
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
    
    

def calculo_outliers (df, cols):
    """
 Calcula y muestra la cantidad y el porcentaje de outliers por columna
    numérica utilizando la regla del rango intercuartílico (IQR).

    Para cada columna en `cols`, define los límites inferior y superior
    (`Q1 - 1.5 * IQR` y `Q3 + 1.5 * IQR`), identifica los valores fuera de
    ese rango e imprime el total y el porcentaje sobre el total de filas
    del DataFrame.

    Args:
        df (pd.DataFrame): DataFrame que contiene las columnas a analizar.
        cols (list | tuple | pd.Index): Nombres de las columnas numéricas
            a evaluar.

    Returns:
        None: Imprime el resumen por consola y no devuelve ningún objeto.
    """
    for col in cols:
        q_75 =df[col].quantile(0.75)
        q_25 = df[col].quantile(0.25)
        rango_itq = q_75 - q_25
        inferior = q_25 - (rango_itq*1.5)
        superior = q_75 + (rango_itq*1.5)

        outliers = df[(df[col] < inferior) | (df[col] > superior)]
        num_outliers = len(outliers)

        per_outliers = round(num_outliers /df.shape[0]*100, 2)

        print(f'En la columna {col.upper()} tenemos un total de {num_outliers} outliers, lo que representa un {per_outliers}% del total')