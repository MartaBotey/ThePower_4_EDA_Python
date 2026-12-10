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
- contact_month: Mes en el que se realizó la interacción con el cliente durante la campaña de marketing. 
- contact_year: Año en el que se realizó la interacción con el cliente durante la campaña de marketing. 
- id_: Un identificador único para cada registro en el dataset. 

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
│   └── bank-additional.csv : dataset inicial
│   └── customer-details.xlsx : dataset inicial
│   └── data_limpios.csv : generado con los datos limpios
├── notebooks/ : hojas de trabajo
│   └── 1_eda_preliminar.ipynb
│   └── 2_limpieza_datos.ipynb
│   └── 3_nulos.ipynb
├── src
│   └── sp_eda.py
│   └── sp_limieza.py
├── .gitignore : ficheros que no se deben transferir al GitHub
└── DataProject_ Proyecto EDA con Python.docx : información inicial del proyecto
└── README.md

### 🛠️ Instalación y requisitos
- Python
- Pandas
- Visual Studio Code

### 📊 Resultados y conclusiones
Para empezar ralizamos un eda preliminar para verificar los datos con los que vamos a trabajar:
    - Muestra aleatoria de 5 filas del DataFrame para poder visualizar todas las columans y alugnos ejemplos de datos.
    - Dimensiones del DataFrame: Nuestro conjunto de datos presenta un total de 43000 filas y 24 columnas.
    - Información general del DataFrame (tipo de datos, nulos,..): 
             - `y` esta como str indicando yes/no, el resto de columnas con Yes/no estan como float, a verificar como los queremos par ralizar el estudio.
             - Las columnas `cons.price.idx` , `cons.conf.idx`, `euribor3` y `nr.employed` se han bajado con un punto en lugar de coma y por lo tanto se consideran strings, se deberan passar a float.
    - Porcentaje de valors nulos por columna: Las columans con más nulos y que se debaran tener en cuenta para los anlaisis son: euribor3m 21.5%, default 20% y age 12%. 
    - Conteo de filas duplicadas: no tenemos duplicados
    - Estadísticas numéricas sin ningun ajuste de valores y sin tener en cuenta los valores str.
            - `pdays`contiene muchas veces el valor 999 ((código típico de «no contactado previamente»).
            - La edad se encutra entre 17 y 98 años
    - Distribución de valores para columans categóricas:
             - La columna `unnamed:0`parece un valor antiguo, que no corresponde con un valore de id, y que o está definido en las columnas de la tabla, se deberá eliminar. 
             - En la columna job observamos que los mas recurrentes son: admin, blue-collar y technician; y los menos recurrentes Student yunemoployed.
             - El tipo de contacto más usado es el celular.
             - En la columna `Poutcome` observamos que 37103 no se contactaron/ o no existian durante la campaña anterior
             -  En la columna `y` hay 38156 NO, clientes que no han suscrito un producto o servicio.
A continuación realizamos la limpieza de los datos que hemos visto y se deben ajustar para faciilitar el análisis. Se genera un nuevo fichero('data_limpios') con los valores ya limpios.

Seguido revisamos los valores nulos:
vemos que `loan`y `marital`, que tiene un porcentaje bajo de nulos,  tienen una clara mayoria y se podria imputar la moda si se necessitan los datos.
la columan ´default´ tine aprox un 21% de nulos pero un 79% tinen resultado no.

En el momento de revisar los nulos vemos:
nulos categóricos: 'job', 'marital', 'education' contienen valores nulos con un % inferior a 5. Para estos passamos los nulso a 'desconocido'.

outliers:
Falsos outliers por concentración (pdays, previous): la regla del IQR los marca solo porque la mayoría de filas tienen el mismo valor (999 en pdays, 0 en previous), haciendo que el rango intercuartílico sea 0. Son datos completamente válidos.
Valor macroeconómico puntual (cons_conf_idx): ese -26,9 corresponde a un mes concreto del índice de confianza del consumidor, no a un dato erróneo.
outliers de 'duration' y 'campaign' no se eliminan: porcentaje relevante y valores reales de negocio. y no contienen nulos

booleanso y data no se tocan y se quedaran con nulos

### 🤝 Contribuciones

Cualquier sugerencia o propuesta de mejora será bienvenida. 

### ✒️ Autor

Marta Botey <br>
Dataset y documentación inicail porcionada por The Power. 