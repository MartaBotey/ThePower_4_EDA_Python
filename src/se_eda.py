# Tratamiento de datos
import numpy as np
import pandas as pd

#Visualización
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import plotly.express as px
import seaborn as sns


# Definición de los colores del gráfico:
COLOR_BASE = plt.cm.viridis(0.35)   # barras normales (azul-verdoso)
COLOR_ALTO = plt.cm.viridis(0.75)   # segmentos por encima de la media (verde)
COLOR_BAJO = plt.cm.viridis(0.10)   # segmentos por debajo de la media (morado oscuro)
COLOR_MEDIA ='red'   # línea de la media global

def revisar_fechas(df, col_llamada='date', col_alta='dt_customer'):
    """Revisa los años y la coherencia de las columnas de fecha.

    Muestra:
    - Los años distintos de cada columna de fecha.
    - Si todas las llamadas son posteriores al alta del cliente y cuántos registros incumplen esa condición.

    Parámetros:
    df : pd.DataFrame : DataFrame con las columnas de fecha (tipo datetime).
    col_llamada : str, opcional : Columna con la fecha de la llamada. Por defecto 'date'.
    col_alta : str, opcional : Columna con la fecha de alta del cliente. Por defecto 'dt_customer'.
    """
    for col in [col_llamada, col_alta]:
        print(f'Valores únicos de los años para {col}: {df[col].dt.year.unique()}')

    print()
    print(f'¿Todas las llamadas son posteriores al alta?: {(df[col_llamada] > df[col_alta]).all()}')
    print(f'{(df[col_llamada] <= df[col_alta]).sum()} registros con llamada anterior o igual al alta')



def preparar_eda(df, mostrar=True):
    """Crea las columnas derivadas que se usan en el EDA.
    Añade al DataFrame original (no devuelve nada):
    - `age_group`: tramo de edad (<=30, 31-45, 46-60, 61+).
    - `antiguedad_anos`: años entre el alta del cliente (`dt_customer`) y la llamada (`date`).
    - `antiguedad_group`: tramo de antigüedad (<=2, 2-4, 4-6, 6+ años).
    - `income_group`: quintil de ingresos, con el rango en miles (k) en la etiqueta.
    - `previous_group`: tramo de contactos previos (0, 1, 2+).
    - `campaign_group`: tramo de llamadas en la campaña (1, 2, 3, 4-5, 6-10, 11+).

    Es seguro ejecutarla más de una vez.

    Parámetros:
    df : pd.DataFrame:  DataFrame con las columnas `age`, `date`, `dt_customer`, `income`, `previous` y `campaign`.
    mostrar : bool, opcional: Si es True, muestra el recuento de cada grupo creado. Por defecto True.
    """
    df['age_group'] = pd.cut(df['age'], bins=[0, 30, 45, 60, 120],
                             labels=['<=30', '31-45', '46-60', '61+'])

    df['antiguedad_anos'] = ((df['date'] - df['dt_customer']).dt.days / 365).round(1)
    df['antiguedad_group'] = pd.cut(df['antiguedad_anos'], bins=[0, 2, 4, 6, 10],
                                    labels=['<=2 años', '2-4 años', '4-6 años', '6+ años'],
                                    include_lowest=True)

    #income quantiles para que salga en mil (k)
    cortes = df['income'].quantile([0, .2, .4, .6, .8, 1]).values
    miles = [round(c / 1000) for c in cortes]
    etiquetas = [f'{miles[i]}-{miles[i + 1]} k' for i in range(5)]
    df['income_group'] = pd.qcut(df['income'], q=5, labels=etiquetas)

    df['previous_group'] = pd.cut(df['previous'], bins=[-1, 0, 1, 10], labels=['0', '1', '2+'])

    df['campaign_group'] = pd.cut(df['campaign'], bins=[0, 1, 2, 3, 5, 10, 100],
                                  labels=['1', '2', '3', '4-5', '6-10', '11+'])

    #bucle para mostrar los valores
    if mostrar:
        for col in ['age_group', 'antiguedad_group', 'income_group', 'previous_group', 'campaign_group']:
            print(f'\n{col.upper()}')
            print(df[col].value_counts().sort_index())
        print('\nANTIGUEDAD_AÑOS')
        print(df['antiguedad_anos'].describe().round(1))



def grafico_variable_objetivo(df, target='y'):
    """Dibuja la distribución de la variable objetivo.
    Muestra el número de clientes de cada valor (0 y 1) y su porcentaje sobre
    el total, encima de cada barra.

    Parámetros:
    df : pd.DataFrame : DataFrame a analizar.
    target : str, opcional : Columna binaria (0/1) a representar. Por defecto 'y'.
    """
    plt.figure(figsize=(6, 4))
    ax = sns.countplot(data=df, x=target, hue=target, palette='viridis', legend=False)

    plt.title('Distribución de la variable objetivo')
    plt.xlabel('¿Contrató el depósito?')
    plt.ylabel('Nº de clientes')
    ax.set_xticks([0, 1])
    ax.set_xticklabels(['No (0)', 'Sí (1)'])

    # Recuento y porcentaje encima de cada barra
    total = len(df)
    for p in ax.patches:
        altura = p.get_height()
        pct = 100 * altura / total
        ax.annotate(f'{int(altura):,}\n({pct:.1f}%)',
                    (p.get_x() + p.get_width() / 2.0, altura),
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

    # Margen superior para que no se corte el texto
    plt.ylim(0, df[target].value_counts().max() * 1.2)
    plt.tight_layout()
    plt.show()



def conversion_por_categoria(df, cols, ordenes=None, mostrar_tabla=False, target='y'):
    """Dibuja la tasa de conversión de una o varias columnas categóricas.
    Por cada columna muestra un gráfico de barras con el porcentaje de conversión y el número de registros (n) de cada categoría, y una línea roja con la media
    global. Los nulos se muestran como `desconocido`. Las etiquetas del eje X se rotan si la columna tiene más de 6 categorías.
    Orden de las barras: el indicado en `ordenes`; si no, el orden natural de las categorías (columnas categóricas o numéricas); si no, de mayor a menor conversión.

    Parámetros:
    df : pd.DataFrame : DataFrame a analizar.
    cols : str | list : Columna o lista de columnas categóricas.
    ordenes : dict, opcional :Orden manual de las categorías, con la forma {columna: [categorías en orden]}.
    mostrar_tabla : bool, opcional : Si es True, muestra también la tabla de cada gráfico.
    target : str, opcional: Columna binaria (0/1) cuya media es la tasa de conversión.
    """
    if isinstance(cols, str):
            cols = [cols]
    ordenes = ordenes or {}
    tasa_global = df[target].mean()

    for col in cols:
        res = (df.groupby(df[col].astype('object').fillna('desconocido'), observed=True)[target]
                 .agg(conversion='mean', n='count'))

        # --- Orden de las barras ---
        orden = ordenes.get(col)
        if orden is None and isinstance(df[col].dtype, pd.CategoricalDtype):
            orden = df[col].cat.categories.tolist()          # orden natural de la categoría
        if orden:
            res = res.reindex(orden)
        elif pd.api.types.is_numeric_dtype(df[col]):
            res = res.sort_index()                            # 0, 1, 2... en orden numérico
        else:
            res = res.sort_values('conversion', ascending=False)

        fig, ax = plt.subplots(figsize=(max(7, len(res) * 0.9), 4))
        barras = ax.bar(res.index.astype(str), res['conversion'], color=plt.cm.viridis(0.35))
        ax.axhline(tasa_global, color='red', ls='--', label=f'Media global ({tasa_global:.1%})')

        for barra, conv, n in zip(barras, res['conversion'], res['n']):
            ax.text(barra.get_x() + barra.get_width() / 2, conv,
                    f'{conv:.1%}\n(n={int(n)})', ha='center', va='bottom', fontsize=8)

        ax.set_title(f'Tasa de conversión por {col}')
        ax.set_ylabel('Tasa de conversión')
        ax.set_ylim(0, res['conversion'].max() * 1.25)
        ax.yaxis.set_major_formatter(mtick.PercentFormatter(1))
        if len(res) > 6:
            plt.xticks(rotation=45, ha='right')
        ax.legend()
        plt.tight_layout()
        plt.show()

        if mostrar_tabla:
            display(res.round(3))




def correlacion_segmentos(df, segmentos=None, target='y', cmap='viridis'):
    """Dibuja la matriz de correlación entre la conversión y los segmentos indicados.
    Cada segmento se convierte en una variable 0/1 (1 si el cliente pertenece
    al grupo) para poder calcular su correlación con `target` y con los demás
    segmentos. No añade columnas al DataFrame original.

    Parámetros:
    df : pd.DataFrame: DataFrame a analizar.
    segmentos : dict, opcional: Diccionario {nombre: función}, donde cada función recibe el DataFrame y devuelve una condición booleana. Por defecto usa los grupos que más
        destacan en el análisis del perfil del cliente.
    target : str, opcional: Columna binaria (0/1) de conversión. Por defecto 'y'.
    cmap : str, opcional: Paleta de colores del mapa de calor. Por defecto 'viridis'.
    """
    if segmentos is None:
        segmentos = {
            'student': lambda d: d['job'] == 'student',
            'retired': lambda d: d['job'] == 'retired',
            'single': lambda d: d['marital'] == 'single',
            'universidad': lambda d: d['education'] == 'university_degree',
            'edad_61+': lambda d: d['age'] > 60,
            'default_desconocido': lambda d: d['default'] == 'desconocido',
        }

    datos = pd.DataFrame({target: df[target], 'age': df['age']})
    for nombre, condicion in segmentos.items():
        datos[nombre] = condicion(df).astype(int)

    plt.figure(figsize=(9, 7))
    sns.heatmap(datos.corr(), annot=True, fmt='.2f', cmap=cmap, vmin=-1, vmax=1)
    plt.title('Correlación entre los grupos que más destacan y la conversión')
    plt.show()



#Coordenadas
def mapa_geografia(df, width=1100, height=550, estatico=True):
    """Dibuja un mapa de dispersión con la tasa de conversión por celdas de 2°.
        
        Parámetros:
    df : pd.DataFrame
        DataFrame con `latitude`, `longitude` e `y`.
    width, height : int, opcional
        Tamaño del gráfico en píxeles.
    estatico : bool, opcional
        Si es True, se muestra como imagen PNG (se ve también en GitHub).
        Si es False, se muestra interactivo (solo en Jupyter).
        """
    
    df_geo = df.dropna(subset=["latitude", "longitude", "y"]).copy()
    df_geo["lat_bin"] = np.floor(df_geo["latitude"] / 2) * 2
    df_geo["lon_bin"] = np.floor(df_geo["longitude"] / 2) * 2

    geo = (
        df_geo.groupby(["lat_bin", "lon_bin"], as_index=False)
        .agg(conversion=("y", "mean"), n=("y", "count"))
    )
    fig = px.scatter_geo(
        geo,
        lat="lat_bin",
        lon="lon_bin",
        color="conversion",
        size="n",
        scope="north america",
        color_continuous_scale="Viridis",
        size_max=12,
        opacity=0.8,
        title="Tasa de conversión por zona (celdas de 2°)",
    )

    fig.update_geos(
        showland=True, landcolor="whitesmoke",
        showcountries=True, countrycolor="grey",
        showsubunits=True, subunitcolor="lightgrey",   # estados
        showcoastlines=True, coastlinecolor="grey",
        showocean=True, oceancolor="aliceblue",
        fitbounds="locations",
    )
    fig.update_layout(
        width=width,
        height=height,
        margin=dict(l=10, r=10, t=40, b=10),
    )
   
    # para ver la imagen en github
    if estatico:
        fig.show(renderer='png')
    else:
        fig.show()


COLS_RANKING = ['job', 'education', 'marital', 'age_group', 'default',
                'poutcome', 'contact', 'previous_group', 'campaign_group', 'antiguedad_group']


def ranking_segmentos(df, cols=None, target='y', n_min=200, top=8):
    """Muestra los segmentos que más y menos convierten, de todas las columnas indicadas.

    Calcula la tasa de conversión de cada categoría de cada columna, descarta las
    que tienen menos de `n_min` registros y dibuja en un único gráfico las `top`
    que más convierten y las `top` que menos. Los segmentos por encima de la media
    global van en verde y los de por debajo, en morado.

    Parámetros:
    df : pd.DataFrame: DataFrame a analizar.
    cols : list, opcional: Columnas categóricas a incluir. Si no se indica, se usan las variables del perfil, el historial, la campaña y la antigüedad (`COLS_RANKING`).
        Requiere haber ejecutado antes `preparar_eda`.
    target : str, opcional: Columna binaria (0/1) cuya media es la tasa de conversión.
    n_min : int, opcional: Número mínimo de registros para que un segmento se tenga en cuenta.
    top : int, opcional: Cuántos segmentos mostrar en cada extremo.
    """
    cols = cols or COLS_RANKING
    tasa_global = df[target].mean()
    filas = []
    for col in cols:
        etiquetas = df[col].astype('object').fillna('desconocido')
        res = df.groupby(etiquetas, observed=True)[target].agg(conversion='mean', n='count')
        for categoria, fila in res.iterrows():
            filas.append({'segmento': f'{col} = {categoria}',
                          'conversion': fila['conversion'], 'n': int(fila['n'])})

    ranking = (pd.DataFrame(filas)
                 .query('n >= @n_min')
                 .sort_values('conversion', ascending=False)
                 .reset_index(drop=True))
    extremos = pd.concat([ranking.head(top), ranking.tail(top)]).drop_duplicates()

    fig, ax = plt.subplots(figsize=(9, 0.45 * len(extremos) + 1.5))
    colores = [COLOR_ALTO if c > tasa_global else COLOR_BAJO for c in extremos['conversion']]
    ax.barh(extremos['segmento'], extremos['conversion'], color=colores)
    ax.axvline(tasa_global, color=COLOR_MEDIA, ls='--', label=f'Media global ({tasa_global:.1%})')

    for i, (conv, n) in enumerate(zip(extremos['conversion'], extremos['n'])):
        x_texto = max(conv, tasa_global) + 0.005      # siempre a la derecha de la línea
        ax.text(x_texto, i, f'{conv:.1%} (n={n:,})', va='center', fontsize=8)

    ax.invert_yaxis()
    ax.set_xlim(0, extremos['conversion'].max() * 1.25)
    ax.xaxis.set_major_formatter(mtick.PercentFormatter(1))
    ax.set_title(f'Segmentos que más y menos convierten (mínimo {n_min} clientes)')
    ax.set_xlabel('Tasa de conversión')
    ax.legend(loc='lower right')
    plt.tight_layout()
    plt.show()



def conversion_por_valor(df, col, target='y'):
    """Dibuja la tasa de conversión de cada valor de una columna numérica, en una línea.
    Útil para columnas con pocos valores distintos (por ejemplo, visitas al mes).
    Cada punto es la tasa de conversión de los clientes con ese valor, y la línea
    roja marca la media global. Muestra también el mínimo y el máximo de clientes por valor.

    Parámetros:
    df : pd.DataFrame : DataFrame a analizar.
    col : str:  Columna numérica a representar en el eje X.
    target : str, opcional: Columna binaria (0/1) cuya media es la tasa de conversión. Por defecto 'y'.
    """
    tasa_global = df[target].mean()
    res = df.groupby(col)[target].agg(conversion='mean', n='count')

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(res.index, res['conversion'], marker='o', color=plt.cm.viridis(0.35))
    ax.axhline(tasa_global, color='red', ls='--', label=f'Media global ({tasa_global:.1%})')

    ax.set_title(f'Tasa de conversión según {col}')
    ax.set_xlabel(col)
    ax.set_ylabel('Tasa de conversión')
    ax.yaxis.set_major_formatter(mtick.PercentFormatter(1))
    ax.legend()
    plt.tight_layout()
    plt.show()

    print(f'Clientes por valor: mínimo {res["n"].min()} | máximo {res["n"].max()}')



def evolucion_mensual(df, target='y'):
    """Dibuja la evolución mensual de la tasa de conversión y del número de contactos.
    Arriba muestra la tasa de conversión de cada mes, con la media global como
    línea roja; abajo, el número de contactos de cada mes.

    Parámetros
    df : pd.DataFrame: DataFrame con una columna `date` de tipo datetime.
    target : str, opcional: Columna binaria (0/1) cuya media es la tasa de conversión. Por defecto 'y'.
    """
    mensual = (df.groupby(df['date'].dt.to_period('M'))[target]
                 .agg(conversion='mean', n='count'))
    mensual.index = mensual.index.to_timestamp()
    tasa_global = df[target].mean()

    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)

    # Conversión mensual
    axes[0].plot(mensual.index, mensual['conversion'], marker='o', color=plt.cm.viridis(0.35))
    axes[0].axhline(tasa_global, color='red', ls='--', label=f'Media global ({tasa_global:.1%})')
    axes[0].set_title('Tasa de conversión mensual')
    axes[0].set_ylabel('Tasa de conversión')
    axes[0].yaxis.set_major_formatter(mtick.PercentFormatter(1))
    axes[0].legend()

    # Número de contactos por mes
    axes[1].bar(mensual.index, mensual['n'], width=20, color=plt.cm.viridis(0.35))
    axes[1].set_title('Nº de contactos por mes')
    axes[1].set_ylabel('Contactos')

    plt.tight_layout()
    plt.show()



def matriz_correlacion(df, target='y', excluir=('latitude', 'longitude', 'date_year', 'date_month'),
                       cmap='viridis'):
    """Dibuja la matriz de correlación de las variables numéricas con la conversión.
    Convierte `target` a 0/1 solo para el gráfico (no modifica el DataFrame), la
    coloca en primer lugar y excluye las columnas indicadas.

    Parámetros:
    df : pd.DataFrame: DataFrame a analizar.
    target : str, opcional: Columna binaria de conversión. Por defecto 'y'.
    excluir : tuple, opcional: Columnas numéricas que no se incluyen (coordenadas, año y mes por defecto).
    cmap : str, opcional: Paleta de colores. Por defecto 'viridis'.
    """
    num = df.select_dtypes('number').drop(columns=list(excluir), errors='ignore')
    num = num.assign(**{target: df[target].astype(int)})
    num = num[[target] + [c for c in num.columns if c != target]]

    plt.figure(figsize=(10, 8))
    sns.heatmap(num.corr(), annot=True, fmt='.2f', cmap=cmap, vmin=-1, vmax=1)
    plt.title('Matriz de correlación de las variables numéricas')
    plt.show()