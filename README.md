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
- id_: Un identificador único para cada registro en el dataset. <br>
⚠️ **Nota sobre la documentación del dataset:** la descripción de columnas facilitada con el proyecto incluía `contact_month` y `contact_year`, pero `bank-additional.csv` no las contiene: en su lugar aparecen `latitude` y `longitude`, que no figuraban en esa descripción. Las coordenadas no pueden ser fechas (sus valores corresponden a ubicaciones en Norteamérica y no se relacionan con `date`), por lo que se trata de una discrepancia entre el documento y el fichero. El año y el mes de contacto se pueden obtener a partir de `date` si hiciera falta.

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
```text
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
│   ├── 1_eda_preliminar.ipynb
│   ├── 2_limpieza_datos.ipynb
│   ├── 3_nulos.ipynb
│   └── 4_EDA.ipynb
│
├── src
│   ├── se_eda.py
│   ├── sl_limieza.py
│   ├── sn_limieza_nulos.py
│   └── sp_preliminar.py
│
├── .gitignore : ficheros que no se deben transferir al GitHub
├── README.md
└── requirements.txt
```
### 🛠️ Instalación y requisitos
- Python
- Pandas
- Visual Studio Code

### 📊 Resultados y conclusiones
#### 1. EDA preliminar y unificación de datos (`1_eda_preliminar.ipynb`)
src:(`src/sp_preliminar.py`)
* **Fuentes y unión:** se revisan `bank-additional.csv` y `customer-details.xlsx` (`data/raw/`). Tras comprobar nulos, duplicados y tipos de datos, se unen por `ID` con un merge: left join y se eliminan las columnas sobrantes (`Unnamed: 0`, `id_`). El resultado intermedio se guarda en `data/processed/bank_customer_merged.csv`.
* **Dimensiones:** 43.000 filas y 28 columnas en esta fase. No hay filas duplicadas y el `ID` es único en todos los registros.
* **Incidencias de formato y tipos:**
  * `y` aparece como texto (`yes`/`no`) y está muy desbalanceada: 38.156 `no` (88,7 %) frente a 4.844 `yes` (11,3 %).
  * `default`, `housing` y `loan` son numéricas decimales (`1.0`/`0.0`) con valores nulos.
  * Las variables decimales (`cons_price_idx`, `cons_conf_idx`, `euribor3m`, `nr_employed`) requieren asegurar su conversión a `float`.
* **Nulos destacados:** `euribor3m` (21,5 %), `default` (21 %) y `age` (12 %).
* **Distribuciones y valores especiales:**
  * `pdays` concentra el valor `999` (código habitual de "no contactado previamente", pero a verificar).
  * `age` va de 17 a 98 años.
  * En `job` destacan `admin.`, `blue-collar` y `technician`; el contacto es sobre todo `cellular`; y en `poutcome` predomina `nonexistent`.

#### 2. Limpieza de datos (`2_limpieza_datos.ipynb`)
src: (`src/sl_limpieza.py`)
* **Limpieza y tipos :** se aplican las transformaciones de formato sobre el conjunto unificado a minusculs y cambiando '.' y '-' por '_'.  También se pasan a nuemricas la columans que contienen coma y debe ser un punto.
* **Variable objetivo:** `y` pasa de `yes`/`no` a numerico (`1`=yes /`0` = no) para poder calcular tasas de conversión.
* **Exportación:** se podria elimnar el id pero se decide conservar por si en un futuro llegaran más datos que se debieran unir a estos.
Se genera `data/processed/data_limpios.csv`.

#### 3. Tratamiento de nulos y outliers (`3_nulos.ipynb`)
src:  (`src/sn_limpieza_nulos.py`)

**Fechas**
* `date` contiene 248 registros nulos, el 0,58 %, y se decide eliminar esas filas porque no se puede saber a qué valor corresponden.

**Nulos categóricos**
* `job`, `marital` y `education` (menos de un 5 % de nulos): se imputan como `desconocido`.

**Revisión de outliers (boxplots en numéricos)**
* Se conservan todos, por ser valores reales y no errores:
  * `duration` (7,15 %) y `campaign` (5,81 %): colas largas legítimas. `duration` solo se conoce tras la llamada.
  * `previous` (13,73 %): el IQR es 0 porque la mayoría de valores es 0; los valores de 1 a 7 son clientes contactados antes.
  * `age` (1,03 %): edades plausibles hasta 98 años.
  * `cons_conf_idx`: un único valor atípico (-26,9), compartido por 475 clientes (1,11 %), que corresponde a un valor concreto del indicador.
* `pdays`: se elimina. No contiene nulos, pero el 96,3 % de los registros vale 999 y el código no es fiable: 4.292 registros con 999 tienen contactos previos según `previous` y `poutcome`. El historial del cliente queda recogido por esas dos columnas, que son coherentes entre sí.

**Nulos numéricos**
* `euribor3m` (21,5 %): se elimina la columna. No se puede recuperar a partir de otros registros de la misma fecha (hay entre 5 y 44 valores distintos por día) y está muy correlacionada con `emp_var_rate` (0,97) y `nr_employed` (0,95), que no tienen nulos.
* `cons_price_idx` (1,1 %): se imputa con la mediana global, más robusta que la media ante valores extremos.
* `age` (11,9 %): se imputa con la mediana de su `job`. Los nulos no se relacionan con la conversión (11,3 % frente a 11,2 %) y la edad típica varía mucho según la ocupación (25 años en `student`, 59 en `retired`).
* `default`, `housing` y `loan`: No se imputan: pasan de numéricas decimales (1.0/0.0/NaN) a texto (`si`/`no`/`desconocido`). En `default` (20,9 % de nulos) los registros sin dato convierten un 5,2 % frente al 12,9 % de los que declaran `no`, por lo que los nulos no son aleatorios y imputarlos ocultaría esa diferencia. En `housing` y `loan` (2,4 %) la conversión es similar con y sin dato.

**Indicadores macroeconómicos**
* No siguen la fecha de la llamada (`date`): el mismo día aparecen casi todos sus valores posibles y sus medias anuales son casi idénticas. Sí varían con la fecha de alta del cliente (`dt_customer`), como se comprueba en el EDA. Se conservan como variables descriptivas.

**Resultado:** `data/processed/data_limpios_nulos.csv`, con 42.752 filas, 26 columnas y sin valores nulos.

#### 4. EDA (`4_EDA.ipynb`)
src:  (`src/se_eda.py`)

**Objetivo:** identificar el perfil de los clientes con mayor probabilidad de contratar un depósito a plazo, comparando la **tasa de conversión** (porcentaje de clientes con `y = True`) entre segmentos. La media global es del 11,3 % (4.811 de 42.752 clientes), por lo que la variable está muy desbalanceada y todo el análisis usa tasas y no recuentos.

**Preparación:** se crean seis columnas derivadas para el análisis: `age_group` (`<=30`, `31-45`, `46-60`, `61+`), `antiguedad_anos` y `antiguedad_group` (años entre el alta del cliente y la llamada), `income_group` (quintiles de ingresos), `previous_group` (`0`, `1`, `2+`) y `campaign_group` (`1`, `2`, `3`, `4-5`, `6-10`, `11+`).

**Resultados por bloques**

1. **Perfil del cliente**
   * **Edad:** es la variable con las diferencias más grandes. Los mayores de 60 convierten un 44,8 % (n = 846), casi 4 veces la media; los menores de 30, un 15,3 % (n = 6926). Los tramos centrales (`31-45` y `46-60`) quedan en el 9,5 % y el 10,0 %.
   * **Ocupación:** destacan `student` (31,4 %) y `retired` (25,3 %); convierten menos `blue_collar` (6,9 %), `services` (8,1 %) y `entrepreneur` (8,2 %).
   * **Estudios y estado civil:** `university_degree` (13,7 %) queda por encima de la media y los estudios básicos por debajo (`basic_9y`, 7,8 %). Los `single` convierten un 13,9 % frente al 10,2 % de `married` y `divorced`.
   * **Situación financiera:** los registros sin dato de `default` convierten un 5,2 %, frente al 12,9 % de quienes declaran `no`. `housing` y `loan` no distinguen a quien contrata (entre el 10,8 % y el 11,6 %).

2. **Hogar e ingresos**
   * `income`, `kidhome`, `teenhome` y `numwebvisitsmonth` no muestran relación con la conversión: todos los grupos quedan entre el 11,0 % y el 11,6 %, y la conversión por número de visitas oscila sin patrón.

3. **Historial y campaña**
   * **Resultado anterior (`poutcome`):** `success` convierte un 65,4 % (n = 1.426), casi 6 veces la media. `failure` también supera la media (14,2 %), mientras que `nonexistent` queda en el 8,8 %.
   * **Contactos previos (`previous`):** 8,8 % sin ninguno, 21,1 % con uno y 50,5 % con dos o más. Se solapa con `poutcome`, pero dentro de cada resultado anterior el número de contactos mantiene su efecto (entre los `failure`, del 12,1 % al 28,0 %).
   * **Canal (`contact`):** `cellular` convierte un 14,7 % frente al 5,2 % de `telephone`.
   * **Llamadas en la campaña (`campaign`):** la conversión baja de forma continua, del 13,0 % con una llamada al 3,0 % con once o más. No demuestra que insistir sea la causa: es probable que se volviera a llamar a quienes no respondían.

4. **Temporalidad:** la conversión mensual oscila entre el 9 % y el 14 % sin tendencia ni estacionalidad, y el volumen es constante (unos 700 contactos al mes).

5. **Contexto económico y antigüedad**
   * `emp_var_rate` y `nr_employed` tienen la relación más fuerte con la conversión: con `emp_var_rate` de -1,1 o inferior convierte entre el 15,8 % y el 52,4 %; desde -0,2 en adelante, entre el 3 % y el 9 %, y ahí está el 67 % de los clientes.
   * Estos indicadores no siguen la fecha de la llamada, pero sí la de alta del cliente (`emp_var_rate` baja de 1,29 en los dados de alta en 2012 a -1,78 en los de 2014). Coherentemente, la antigüedad se asocia con la conversión: 19,6 % con menos de 2 años frente al 5,1 % con 6 o más.
   * Correlaciones con la conversión: `duration` (0,41, solo se conoce tras la llamada), `nr_employed` (-0,36), `emp_var_rate` (-0,30) y `previous` (0,23).

6. **Geografía:** las coordenadas caen en un bloque rectangular sobre Norteamérica, lo que no es coherente con un banco portugués, y cada registro tiene una ubicación única. Al agrupar por zonas no se observa ningún patrón, por lo que no se consideran fiables.

**Conclusiones**

* **Segmentos que más convierten:** clientes con historial positivo (`poutcome = success`, 65,4 %) o varios contactos previos (50,5 %), mayores de 60 años (44,8 %), estudiantes (31,4 %), jubilados (25,3 %) y clientes con menos de 2 años de antigüedad (19,6 %).
* **Segmentos que menos convierten:** contacto por `telephone` (5,2 %), 11 o más llamadas en la campaña (3,0 %), sin dato de `default` (5,2 %), `blue_collar` y `services`.

**Recomendaciones** (a partir de asociaciones, no de causas demostradas)
1. Priorizar a los clientes con historial de contratación o contactos previos.
2. Contactar por móvil antes que por teléfono fijo.
3. Valorar limitar el número de intentos por cliente: a partir de la cuarta llamada la conversión baja del 9 %.
4. Dar más peso a mayores de 60, jubilados, estudiantes y clientes recientes.

**Limitaciones**
* Los perfiles se solapan (indicadores macro, antigüedad e historial), por lo que los efectos no se suman.
* Todo son asociaciones, no causas.
* `duration` solo se conoce tras la llamada, por lo que no sirve para decidir a quién llamar.
* El 12 % de las edades están imputadas con la mediana de su `job`.
* Algunos segmentos tienen pocos clientes (por ejemplo, 846 en `61+`), por lo que sus porcentajes tienen un margen de error de varios puntos. Las diferencias que se destacan son mucho mayores que ese margen; las diferencias de un punto o menos entre grupos grandes se consideran ruido.

### 🤝 Contribuciones

Cualquier sugerencia o propuesta de mejora será bienvenida. 

### ✒️ Autor

Marta Botey <br>
Dataset y documentación inicail proporcionada  por The Power. 
