# ThePower_4_EDA_Python

# 📖  Proyecto: DataProject: Proyecto EDA con Python

### 📌 Descripción
Este proyecto analiza datos de campañas de marketing directo realizadas por una institución bancaria portuguesa. Las campañas se llevaron a cabo mediante llamadas telefónicas con el objetivo de que los clientes contrataran un depósito a plazo.

El conjunto de datos principal es bank-additional.csv, que contiene información demográfica de los clientes, datos relacionados con campañas de marketing anteriores y diversos indicadores económicos.
Las columnas que tenemos en el primer dataset ('bank-additional.csv') son:
- age: La edad del cliente. 
- job: La ocupación o profesión del cliente. 
- marital: El estado civil del cliente. 
- education: El nivel educativo del cliente. 
- default: Indica si el cliente tiene algún historial de incumplimiento de pagos (1: Sí, 0: No). 
- housing: Indica si el cliente tiene un préstamo hipotecario (1: Sí, 0: No). 
- loan: Indica si el cliente tiene algún otro tipo de préstamo (1: Sí, 0: No). 
- contact: El método de contacto utilizado para comunicarse con el cliente. 
- duration: La duración en segundos de la última interacción con el cliente. 
- campaign: El número de contactos realizados durante esta campaña para este cliente. 
- pdays: Número de días que han pasado desde la última vez que se contactó con el cliente durante esta campaña. 
- previous: Número de veces que se ha contactado con el cliente antes de esta campaña. 
- poutcome: Resultado de la campaña de marketing anterior. 
- emp.var.rate: La tasa de variación del empleo. 
- cons.price.idx: El índice de precios al consumidor. 
- cons.conf.idx: El índice de confianza del consumidor. 
- euribor3m: La tasa de interés de referencia a tres meses. 
- nr.employed: El número de empleados. 
- y: Indica si el cliente ha suscrito un producto o servicio (Sí/No). 
- date: La fecha en la que se realizó la interacción con el cliente. 
- latitude: coordenadas de latitude
- longitude: coordenadas de longitud
- id_: Un identificador único para cada registro en el dataset. 

Las columnas latitude y longitude no estaban indicadas en el fichero inicial del proyecto, reemplazan contact_month y contact_year.

El segundo set de datos ('customer-details.xlsx') es un archivo Excel que nos da información sobre las características demográficas y comportamiento de compra de los clientes del banco. Este Excel consta de 3 hojas de trabajo diferentes, en cada una de ellas tenemos los clientes que entraron en el banco en diferentes años. Sus columnas son:
- Income: Representa el ingreso anual del cliente en términos monetarios.
- Kidhome: Indica el número de niños en el hogar del cliente.
- Teenhome: Indica el número de adolescentes en el hogar del cliente.
- Dt_Customer: Representa la fecha en que el cliente se convirtió en cliente de la empresa.
- NumWebVisitsMonth: Indica la cantidad de visitas mensuales del cliente al sitio web de la empresa.
- ID: Identificador único del cliente.

### 🎯 Objetivos
Realizar un análisis exploratorio de los datos aportados por the Powe utizando Python.
Requisitos del proyecto:
-  Transformación y limpieza de los datos.
- Análisis descriptivo de los datos.
- Visualización de los datos.
- Informe explicativo del análisis.

### 📂 Estructura del proyecto

ThePower_4_EDA_Python
├── data/
│   └── processed (generados)
│   │   ├──  bank_customer_merged.csv
│   │   ├── data_limpios_nulos.csv
│   │   └── data_limpios.csv
│   └── raw (datos originales)
│   │   ├── bank-additional.csv : dataset inicial
│   │   └──customer-details.xlsx : dataset inicial
│
├── notebooks/ : hojas de trabajo
│   └── 1_eda_preliminar.ipynb
│   └── 2_limpieza_datos.ipynb
│   └── 3_nulos.ipynb
│
├── src
│   └── sp_eda.py
│   └── sp_limieza.py
│   └── sp_limieza_nulos.py
│
├── .gitignore : ficheros que no se deben transferir al GitHub
└── README.md

### 🛠️ Instalación y requisitos
- Python
- Pandas
- Visual Studio Code

### 📊 Resultados y conclusiones
1. EDA preliminar y unificación de datos (`1_eda_preliminar.ipynb`)
* **Fuentes y unión:** Se revisan `bank-additional.csv` y `customer-details.xlsx` (`data/raw/`). Tras comprobar nulos, duplicados y tipos de datos, se unen por `ID` mediante *merge, empleando left join* y se eliminan columnas sobrantes (`Unnamed: 0`, `id_`), guardando el resultado intermedio en `data/processed/bank_customer_merged.csv`.
* **Dimensiones y muestra:** Se revisa una muestra aleatoria de 5 filas, el volumen total (43.000 filas y 28 columnas en esta fase) y los tipos de datos (`info()`). Los id son todo valores únicos.
* **Incidencias de formato y tipos:**
  * `y` aparece como texto (`yes`/`no`), mientras que otras columnas binarias (`default`, `housing`, `loan`) presentan formatos distintos o valores nulos que conviene revisar para el análisis. Hay una gran diferencia entre ellos: no =38156 y yes= 4844
  * Las variables decimales (`cons_price_idx`, `cons_conf_idx`, `euribor3m`, `nr_employed`) requieren asegurar su conversión a tipo numérico (`float`).
* **Nulos y duplicados:** No hay filas duplicadas exactas. Destacan los porcentajes de nulos en `euribor3m` (21,5 %), `default` (21 %) y `age` (12 %). En los ID no tenemos duplicados.
* **Distribuciones y valores especiales:**
  * `pdays` concentra el valor `999` (código habitual de no contactado previamente).
  * `age` se mueve aproximadamente entre los 17 y los 98 años.
  * En variables categóricas, destacan `admin`, `blue-collar` y `technician` en `job`, el contacto cellular, un alto peso de valores sin contacto/no existentes en `poutcome` y el desbalanceo de `y` hacia `no` (38.156 casos).

## 2. Limpieza de datos y ampliación a 29 columnas (`2_limpieza_datos.ipynb`)
* **Limpieza y tipos (`src/sp_limpieza.py`):** Se aplican las transformaciones de formato y limpieza sobre el conjunto unificado y se genera `data/processed/data_limpios.csv`.
* **Columnas booleanas (`default`, `housing`, `loan`, `y`):** Se reemplaza la columan `y` que contenia valores 'yes/no' a 1/0 para que podamos  al lado de la `y` para que tenga formato booleano. Se elimina la columna `y` y se convierten las otras tres columnas a booleanas.
* **Nuevas columnas de año y mes (`contact_year` y `contact_month`):** se extraen el año y el mes a partir de `date` y se insertan justo después para facilitar el análisis de la evolución temporal de las conversiones.
* **Exportación y columna `ID`:** al generar `data_limpios` se usa `index=False` para no guardar el índice de pandas y se prescinde de `ID` (ya validado y usado en el *merge*), ya que un identificador no aporta información analítica para el EDA. 

## 3. Tratamiento de nulos y análisis de outliers (`3_nulos.ipynb`)
* **Nulos categóricos (`src/sp_limpieza_nulos.py`):** En `job`, `marital` y `education` (con menos de un 5 % de nulos) se imputan los nulos como `'desconocido'`.
**Nulos numéricos:** 
 `cons_price_idx` presenta valores nulos tras las transformaciones, se imputan con la mediana por tratarse de una proporción baja y ser robusta frente a valores extremos.
Se revisa el impacto de los nulos y se decide qué se imputa puntualmente y qué no se toca en esta etapa (como booleanos, fechas, `euribor3m` con un 21,5 %, `default` con un 21 % y `age` con un 12 %), dejando el resultado en `data/processed/data_limpios_nulos.csv`.
* **Revisión de outliers (boxplots):**
  * `pdays` y `previous`: el IQR es 0 por la alta concentración en `999` y `0`; son valores válidos y no se eliminan.
  * `cons_conf_idx`: valores puntuales como `-26,9` corresponden a un momento macroeconómico concreto y se conservan.
  * `duration` y `campaign`: presentan valores altos reales de campaña; no se eliminan para no perder información relevante.






### 🤝 Contribuciones

Cualquier sugerencia o propuesta de mejora será bienvenida. 

### ✒️ Autor

Marta Botey <br>
Dataset y documentación inicail porcionada por The Power. 