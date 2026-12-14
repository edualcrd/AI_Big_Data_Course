import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Boletín 2 · Pandas: tablas, selección, resúmenes y unión

    **Machine Learning · Unidad 1 · Capítulo 1.5**

    Este boletín tiene **10 ejercicios** y sigue el orden del capítulo, con el caso
    conductor de TechShop:

    | Bloque | Ejercicios | Tema |
    |---|---|---|
    | 1 · Series, tablas y carga | 1 a 3 | `Series`, `DataFrame`, `read_csv`, inspección, `loc` e `iloc` |
    | 2 · Filtrar y transformar | 4 a 6 | condiciones, orden, columnas nuevas, texto y fechas |
    | 3 · Faltantes y resúmenes | 7 y 8 | `NaN`, imputar o eliminar, `groupby`, `pivot_table` |
    | 4 · Combinar y preparar | 9 y 10 | `merge`, cardinalidad, `X` e `y` |

    La dificultad **sube poco a poco**: los ejercicios 1 a 3 son básicos y el 10
    repasa lo anterior.
    """)
    return


@app.cell
def _():
    # Rellena tus datos antes de empezar.
    alumno = "Eduardo Alcaide Rodríguez"
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Cómo trabajar con este boletín

    Cada ejercicio tiene tres partes:

    1. Una celda con el **enunciado**.
    2. Una celda de **código**, con los datos ya escritos. Escribe tu código
       debajo de cada apartado.
    3. Una celda **«Tu respuesta»**: haz **doble clic** para editarla y escribe tu
       explicación.

    **Reglas de marimo.**

    - **Un nombre solo puede crearse en una celda** (variables, funciones e
      importaciones). Si dos celdas crean el mismo nombre, marimo da error. Usa
      nombres distintos en cada ejercicio, o empieza el nombre por `_`
      (`_fila`) para que sea privado de esa celda.
    - **No modifiques** la tabla `pedidos`. Si necesitas cambiarla, trabaja con
      una copia: `.copy()`.
    - Muestra los resultados con `print()`.
    - Usa operaciones de Pandas, **sin bucles** sobre las filas.
    - La **primera celda** (`import marimo as mo`) es necesaria: no la borres.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto: resultado correcto,
    código **comentado y legible**, y una **justificación** breve en «Tu
    respuesta».

    **Un hábito útil.** Antes de ejecutar, **predice la `shape`** del resultado.

    **Entrega.** Guarda el archivo y súbelo a la tarea de Moodle. Los apartados
    marcados *Ampliación (opcional)* no son obligatorios.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Importaciones y datos

    Esta celda crea la tabla `pedidos` que usarán varios ejercicios: 16 pedidos
    de TechShop. **No la modifiques.** Fíjate en que `edad_cliente` tiene
    valores que faltan y en que `fecha_pedido` es texto.

    | Columna | Significado |
    |---|---|
    | `id_pedido`, `fecha_pedido` | identificador y fecha del pedido |
    | `producto`, `ciudad`, `canal` | qué se compró, dónde y por qué canal |
    | `cantidad`, `precio_unitario` | unidades y precio de cada una (€) |
    | `edad_cliente` | edad del cliente (puede faltar) |
    | `devuelto` | 1 si el pedido se devolvió, 0 si no |
    """)
    return


@app.cell
def _():
    import io

    import pandas as pd

    pedidos = pd.DataFrame(
        {
            "id_pedido": [f"P-{n:03d}" for n in range(1, 17)],
            "fecha_pedido": [
                "2026-01-05", "2026-01-12", "2026-01-20", "2026-02-02",
                "2026-02-09", "2026-02-17", "2026-02-25", "2026-03-03",
                "2026-03-11", "2026-03-18", "2026-03-26", "2026-04-04",
                "2026-04-14", "2026-04-22", "2026-04-30", "2026-05-06",
            ],
            "producto": [
                "Teclado", "Monitor", "Ratón", "Webcam",
                "Auriculares", "Teclado", "Monitor", "Hub USB",
                "Ratón", "Auriculares", "Monitor", "Webcam",
                "Teclado", "Hub USB", "Auriculares", "Ratón",
            ],
            "ciudad": [
                "Madrid", "Sevilla", "Madrid", "Valencia",
                "Madrid", "Sevilla", "Madrid", "Valencia",
                "Sevilla", "Valencia", "Valencia", "Madrid",
                "Madrid", "Sevilla", "Sevilla", "Valencia",
            ],
            "canal": [
                "online", "tienda", "online", "online",
                "tienda", "online", "online", "tienda",
                "tienda", "online", "tienda", "online",
                "tienda", "online", "online", "online",
            ],
            "cantidad": [1, 1, 3, 2, 1, 2, 2, 4, 2, 1, 1, 1, 3, 2, 2, 5],
            "precio_unitario": [
                45.0, 180.0, 20.0, 60.0, 75.0, 45.0, 180.0, 15.0,
                20.0, 75.0, 170.0, 60.0, 45.0, 15.0, 75.0, 20.0,
            ],
            "edad_cliente": [
                34, 52, None, 28, 41, None, 37, 23,
                45, 31, None, 29, 48, 26, 39, 33,
            ],
            "devuelto": [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0],
        }
    )
    return io, pd, pedidos


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Series, tablas y carga

    ## Ejercicio 1 · Series y DataFrames

    *Nivel: básico · Capítulo 1.5 · secciones 1 y 2*

    Una **Series** es una columna con etiquetas; un **DataFrame** es una tabla.

    **Se pide:**

    1. Crea una Series `precios` con `precios_lista` y los nombres como índice.
       Muéstrala, con su `dtype` y su `shape`.
    2. Muestra el precio del monitor **por etiqueta** y el del tercer producto
       **por posición**.
    3. Muestra los precios con un 21 % de IVA (sin cambiar `precios`).
    4. Crea un DataFrame `catalogo` con las tres listas (`producto`,
       `categoria`, `precio`). Muestra su `shape` y sus `dtypes`.
    5. Pasa la columna `precio` a NumPy y muestra el tipo y la `shape` del
       resultado.

    En «Tu respuesta»: diferencias entre una Series y un array de NumPy, y entre
    `precios["Monitor"]` y `precios.iloc[1]`.
    """)
    return


@app.cell
def _(pd):
    # Datos del ejercicio (no los modifiques)
    nombres_productos = ["Teclado", "Monitor", "Webcam", "Ratón"]
    precios_lista = [45.0, 180.0, 60.0, 20.0]
    categorias_lista = ["Periféricos", "Pantallas", "Periféricos", "Periféricos"]

    # 1. La Series de precios
    # Crea una Series usando los nombres de los productos como etiquetas del índice.
    precios = pd.Series(precios_lista, index=nombres_productos)
    # Muestra los valores, el tipo de dato almacenado y sus dimensiones.
    print(precios)
    print("dtype:", precios.dtype)
    print("shape:", precios.shape)

    # 2. Por etiqueta y por posición
    # Con esto vemos el precio del gracias a su etiqueta y al tercer elemento por su posición.
    print("Monitor:", precios["Monitor"])
    print("Tercer producto:", precios.iloc[2])

    # 3. Precios con IVA
    # se multiplican todos los precios por 1,21 sin modificar la Series original.
    print(precios * 1.21)

    # 4. El DataFrame
    # Esto construye una tabla con las tres listas, asociando cada una a su columna.
    catalogo = pd.DataFrame({"producto": nombres_productos, "categoria": categorias_lista, "precio": precios_lista,})

    # Muestra la tabla, las dimensiones y el tipo de dato de cada columna.
    print(catalogo)
    print("shape:", catalogo.shape)
    print(catalogo.dtypes)

    # 5. De Pandas a NumPy
    # Convierte la columna de precios en un array de NumPy.
    precios_numpy = catalogo["precio"].to_numpy()
    # Comprueba el contenido, la clase del objeto y sus dimensiones.
    print(precios_numpy)
    print("tipo:", type(precios_numpy))
    print("shape:", precios_numpy.shape)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Una Series de Pandas se diferencia de un array de NumPy en que incluye un índice etiquetado (además de poder tener nombre) y alinea automáticamente los datos por etiqueta al operar, mientras que un array de NumPy solo indexa por posición entera.

    La diferencia entre precios["Monitor"] y precios.iloc[1] es que el primero accede por etiqueta  (siempre devolverá el precio del monitor aunque cambie el orden de la Series) y el segundo accede por posición física (el segundo elemento, sea cual sea).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · Cargar e inspeccionar un CSV

    *Nivel: básico · Capítulo 1.5 · sección 3*

    Antes de usar una tabla hay que **mirarla**. `texto_resenas` contiene un
    CSV de reseñas, escrito dentro del propio cuaderno. Se lee con
    `pd.read_csv(io.StringIO(texto_resenas))`, igual que si fuera un archivo.

    **Se pide:**

    1. Lee las reseñas en un DataFrame `resenas`. Muestra su `shape` y las
       primeras 3 filas.
    2. Muestra `dtypes` e `info()`.
    3. Cuenta los **faltantes por columna** y las **filas duplicadas**.
    4. Muestra `describe()` de `puntuacion` y los `value_counts()` de
       `producto`.

    En «Tu respuesta»: ¿qué columnas tienen faltantes? ¿Por qué `puntuacion` es
    `float64` si solo hay números enteros? ¿Qué harías con la fila duplicada?
    """)
    return


@app.cell
def _(io, pd):
    # Datos del ejercicio (no los modifiques)
    texto_resenas = "\n".join(
        [
            "id_resena,producto,puntuacion,comentario",
            "R-01,Teclado,5,Muy cómodo",
            "R-02,Monitor,4,Buena imagen",
            "R-03,Webcam,,",
            "R-04,Ratón,3,Algo pequeño",
            "R-05,Teclado,4,",
            "R-06,Monitor,5,Perfecto",
            "R-07,Ratón,3,Algo pequeño",
            "R-04,Ratón,3,Algo pequeño",
        ]
    )

    # 1. Leer y mirar
    # Lee el texto CSV como si fuera un archivo y lo carga en un data frame.
    resenas = pd.read_csv(io.StringIO(texto_resenas))
    # imprimimos las dimensiones de la tabla y sus tres primeras filas.
    print("shape:", resenas.shape)
    print(resenas.head(3))

    # 2. Tipos
    # imprimimos el tipo de dato de cada columna y un resumen general de la tabla.
    print("\ndtypes:\n", resenas.dtypes)
    print("\ninfo:")
    resenas.info()

    # 3. Faltantes y duplicados
    # contamos los valores nulos por columna y las filas duplicadas completas.
    print("\nFaltantes por columna:\n", resenas.isna().sum())
    print("\nFilas duplicadas:", resenas.duplicated().sum())

    # 4. Resúmenes
    # resumimoos estadísticamente las puntuaciones y cuenta las apariciones de cada producto.
    print("\ndescribe de puntuacion:\n", resenas["puntuacion"].describe())
    print("\nvalue_counts de producto:\n", resenas["producto"].value_counts())
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Columnas con faltantes: puntuacion (1 faltante, en R-03) y comentario (2 faltantes, en R-03 y R-05).

    - Por qué puntuacion es float64: El tipo entero estándar de NumPy (int64) no puede representar valores NaN. Como falta la puntuación en R-03, Pandas promociona toda la columna a float64 para alojar el faltante.

    - Qué haría con la fila duplicada: La fila R-04 aparece repetida de forma idéntica (mismo id_resena). La eliminaría con drop_duplicates() porque se trata de un registro duplicado por error que distorsionaría el conteo de reseñas y la puntuación media del Ratón.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · Seleccionar columnas y filas

    *Nivel: básico · Capítulo 1.5 · secciones 4.1 y 4.3*

    Trabaja con `tabla_ej3`, una copia de `pedidos`.

    **Se pide:**

    1. Selecciona la columna `producto` (una Series) y las columnas `producto`,
       `cantidad` y `precio_unitario` (un DataFrame). Muestra el tipo y la
       `shape` de cada una.
    2. Con `loc`, selecciona las filas con etiqueta **0 a 2** y las columnas
       `id_pedido` y `ciudad`. Muestra el resultado y su `shape`.
    3. Con `iloc`, selecciona las filas de posición **0 a 2** y las columnas de
       posición **0 a 1**. Muestra el resultado y su `shape`.
    4. Muestra el último pedido con `iloc`.
    5. Pon `id_pedido` como índice (`set_index`) y muestra con `loc` el pedido
       `"P-007"`.

    En «Tu respuesta»: ¿por qué los apartados 2 y 3 tienen distinto número de
    filas? ¿Qué diferencia hay entre `pedidos["producto"]` y
    `pedidos[["producto"]]`?
    """)
    return


@app.cell
def _(pedidos):
    # Trabaja con esta copia de pedidos
    tabla_ej3 = pedidos.copy()

    # 1. Una columna (Series) y varias columnas (DataFrame)
    # Selecciona una columna  (Series) y varias columnas como dataframe.
    _una_col = tabla_ej3["producto"]
    _varias_cols = tabla_ej3[["producto", "cantidad", "precio_unitario"]]
    # Muestra el tipo de objeto y las dimensiones de cada selección.
    print("Una columna:", type(_una_col), _una_col.shape)
    print("Varias columnas:", type(_varias_cols), _varias_cols.shape)

    # 2. loc: por etiqueta (el final se incluye)
    # Selecciona las etiquetas de fila 0, 1 y 2 y las dos columnas indicadas.
    _res_loc = tabla_ej3.loc[0:2, ["id_pedido", "ciudad"]]
    print("\nloc (0 a 2):\n", _res_loc)
    print("shape:", _res_loc.shape)

    # 3. iloc: por posición (el final se excluye)
    # Selecciona las posiciones de fila 0 y 1 y la columna de posición 0.
    _res_iloc = tabla_ej3.iloc[0:2, 0:1]
    print("\niloc (0 a 2, cols 0 a 1):\n", _res_iloc)
    print("shape:", _res_iloc.shape)

    # 4. El último pedido
    # usa el índice -1 para obtener la última fila de la tabla.
    print("\nÚltimo pedido:\n", tabla_ej3.iloc[-1])

    # 5. id_pedido como índice
    # Establece el identificador como índice y localiza el pedido P-007.
    _por_id = tabla_ej3.set_index("id_pedido")
    print("\nPedido P-007:\n", _por_id.loc["P-007"])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Por qué los apartados 2 y 3 tienen distinto número de filas: loc[0:2] selecciona por etiqueta e incluye el extremo final (filas 0, 1 y 2 → 3 filas). En cambio, iloc[0:2] selecciona por posición, igual que el slicing de Python, y excluye el extremo final (filas 0 y 1 → 2 filas).

    - Diferencia entre pedidos["producto"] y pedidos[["producto"]]: pedidos["producto"] devuelve una Series unidimensional (shape (16,)), mientras que pedidos[["producto"]] (al pasar una lista) devuelve un DataFrame bidimensional de una columna (shape (16, 1)).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Filtrar y transformar

    ## Ejercicio 4 · Filtrar y ordenar

    *Nivel: básico · Capítulo 1.5 · secciones 4.2 y 4.4*

    Un filtro es una **condición booleana** aplicada a la tabla: se queda con las
    filas donde es `True`. Usa `&` (y), `|` (o) y paréntesis en cada condición.

    **Se pide**, con `tabla_ej4` (una copia de `pedidos`):

    1. ¿Cuántos pedidos son del canal `online`?
    2. Muestra el `id_pedido` y el `producto` de los pedidos **online de Madrid**
       con `cantidad` de **2 o más**.
    3. ¿Cuántos pedidos son de **Madrid o Sevilla**? Usa `isin`.
    4. Muestra cuántos clientes tienen entre **30 y 40 años** (ambos incluidos),
       con `between`.
    5. Muestra los **tres clientes más jóvenes** (`id_pedido` y `edad_cliente`)
       ordenando con `sort_values`.

    En «Tu respuesta»: ¿por qué `pedidos[pedidos["canal"] == "online"]` lleva
    `pedidos` dos veces? ¿Dónde aparecen los pedidos sin edad en el apartado 4 y
    en el 5?
    """)
    return


@app.cell
def _(pedidos):
    # Trabaja con esta copia de pedidos
    tabla_ej4 = pedidos.copy()

    # 1. Pedidos online
    # Genera una condición para el canal online y suma los True para contar los pedidos.
    _n_online = (tabla_ej4["canal"] == "online").sum()
    print("Pedidos online:", _n_online)

    # 2. Madrid, online y cantidad >= 2
    # combinamos las tres condiciones con AND (&) para obtener solo las filas que las cumplen.
    _filtro_madrid = ((tabla_ej4["canal"] == "online") & (tabla_ej4["ciudad"] == "Madrid") & (tabla_ej4["cantidad"] >= 2))

    # ahora aplicamos la máscara y muestra únicamente el identificador y el producto.
    print("\nOnline de Madrid con cantidad >= 2:\n", tabla_ej4.loc[_filtro_madrid, ["id_pedido", "producto"]],)

    # 3. Madrid o Sevilla
    # Comprueba si la ciudad pertenece a la lista y cuenta las coincidencias.
    _n_mad_sev = tabla_ej4["ciudad"].isin(["Madrid", "Sevilla"]).sum()
    print("\nPedidos de Madrid o Sevilla:", _n_mad_sev)

    # 4. Edad entre 30 y 40 (ambos incluidos por defecto en between)
    # Cuenta las edades que están dentro del intervalo, incluidos sus extremos.
    _n_30_40 = tabla_ej4["edad_cliente"].between(30, 40).sum()
    print("\nClientes entre 30 y 40 años:", _n_30_40)

    # 5. Los tres más jóvenes
    # ordenamos la edad ascendentemente, tomamos las tres primeras filas y seleccionamos las columnas solicitadas.
    _jovenes = tabla_ej4.sort_values("edad_cliente").head(3)[["id_pedido", "edad_cliente"]]
    print("\nTres clientes más jóvenes:\n", _jovenes)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Por qué pedidos[pedidos["canal"] == "online"] lleva pedidos dos veces: Primero se evalúa pedidos["canal"] == "online", que genera una máscara booleana (una Series de True y Fals). Después se pasa esa máscara dentro de pedidos[...] para quedarse solo con las filas donde la condición es True.

    - Dónde aparecen los pedidos sin edad (NaN): En el apartado 4 (between), toda comparación con NaN devuelve False, por lo que quedan excluidos del conteo. En el apartado 5 (sort_values), Pandas envía por defecto los NaN al final (na_position="last"), de modo que no aparecen entre los 3 más jóvenes.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Columnas nuevas

    *Nivel: básico · Capítulo 1.5 · sección 5*

    Se crea una columna nueva a partir de otras con una sola operación, sin
    bucles. Trabaja sobre una **copia**: `pedidos_ej5 = pedidos.copy()`.

    **Se pide:**

    1. Crea `total` = `cantidad` × `precio_unitario`. Muestra `id_pedido` y
       `total` de las 3 primeras filas.
    2. Crea `pedido_grande` (`True` si `total` es **100 o más**) y cuenta cuántos
       hay.
    3. Crea `tramo` con `pd.cut`: de 0 a 50 `"bajo"`, de 50 a 100 `"medio"`, de
       100 a 200 `"alto"` y más de 200 `"muy alto"`. Muestra cuántos pedidos hay
       en cada tramo.
    4. Muestra los **tres pedidos con mayor `total`** (`id_pedido`, `producto` y
       `total`) con `nlargest`.
    5. Comprueba que `pedidos` **no** tiene la columna `total`.

    En «Tu respuesta»: ¿en qué tramo cae un pedido de exactamente 100 €? ¿Por qué
    `pedidos` no ha cambiado?
    """)
    return


@app.cell
def _(pd, pedidos):
    # Trabaja sobre una copia
    pedidos_ej5 = pedidos.copy()

    # 1. total
    # Calcula el importe de cada pedido multiplicando unidades por precio unitario.
    pedidos_ej5["total"] = pedidos_ej5["cantidad"] * pedidos_ej5["precio_unitario"]
    # Muestra el identificador y el total de las tres primeras filas.
    print("Primeras 3 filas:\n", pedidos_ej5[["id_pedido", "total"]].head(3))

    # 2. pedido_grande
    # Crea una columna booleana que indica si el total alcanza los 100 euros.
    pedidos_ej5["pedido_grande"] = pedidos_ej5["total"] >= 100
    # Suma los valores True para contar los pedidos grandes.
    print("\nNúmero de pedidos grandes (>= 100 €):", pedidos_ej5["pedido_grande"].sum())

    # 3. tramo con pd.cut (intervalos cerrados por la derecha por defecto)
    # Clasifica cada importe en uno de los intervalos definidos y asigna su etiqueta.
    pedidos_ej5["tramo"] = pd.cut(pedidos_ej5["total"], bins=[0, 50, 100, 200, float("inf")], labels=["bajo", "medio", "alto", "muy alto"],)

    # Cuenta los pedidos de cada tramo y ordena las categorías por su índice.
    print("\nPedidos por tramo:\n", pedidos_ej5["tramo"].value_counts().sort_index())

    # 4. Los tres mayores
    # Obtiene los tres importes más altos y muestra solo las columnas necesarias.
    print( "\nTres mayores pedidos:\n", pedidos_ej5.nlargest(3, "total")[["id_pedido", "producto", "total"]],)

    # 5. El original no cambia
    # Comprueba que la columna total solo se añadió a la copia, no a pedidos.
    print("\n¿'total' está en pedidos original?:", "total" in pedidos.columns)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Tramo de un pedido de exactamente 100 €:** Cae en "medio", porque pd.cut usa intervalos cerrados por la derecha por defecto (right=True), es decir:(0, 50], (50, 100], (100, 200] y(200, inf].

    - Por qué pedidos no ha cambiado: Porque al inicio creamos una copia independiente en memoria con pedidos.copy(), por lo que las columnas añadidas a pedidos_ej5 no modifican la tabla original.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 6 · Texto y fechas

    *Nivel: medio · Capítulo 1.5 · sección 6*

    Los datos reales vienen con mayúsculas y espacios inconsistentes, y las
    fechas llegan como texto. Si no se corrigen, `"madrid"` y `"Madrid "` son
    **dos ciudades distintas**. Trabaja con `registros_ej6`, una copia de
    `registros`.

    **Se pide:**

    1. Crea `ciudad_limpia` quitando espacios (`strip`) y poniendo la inicial en
       mayúscula (`title`). Muestra cuántas ciudades distintas hay (`nunique`)
       **antes** y **después**.
    2. Cuenta cuántos productos son **teclados** con `str.contains`
       (sin distinguir mayúsculas).
    3. Convierte `fecha_pedido` a fecha con `pd.to_datetime` y
       `format="%Y-%m-%d"`. Muestra el `dtype`.
    4. Crea `mes` y `dia_semana` (0 = lunes) con `.dt`. Muestra la tabla.
    5. Muestra cuántos **días** pasan entre el primer y el último pedido.

    En «Tu respuesta»: ¿por qué conviene convertir las fechas en vez de dejarlas
    como texto? ¿Qué pasaría en un `groupby("ciudad")` sin limpiar?
    """)
    return


@app.cell
def _(pd):
    # Datos del ejercicio (no los modifiques)
    registros = pd.DataFrame(
        {
            "ciudad": ["  madrid", "SEVILLA ", "Valencia", " madrid ", "sevilla"],
            "producto": [
                "Teclado USB", "Monitor 24", "teclado inalámbrico", "Webcam HD", "Ratón USB",
            ],
            "fecha_pedido": [
                "2026-01-15", "2026-02-03", "2026-02-20", "2026-03-08", "2026-03-30",
            ],
        }
    )
    registros_ej6 = registros.copy()

    # 1. Limpiar la ciudad
    # Elimina espacios sobrantes y normaliza el formato de los nombres de ciudad.
    registros_ej6["ciudad_limpia"] = registros_ej6["ciudad"].str.strip().str.title()
    # Compara el número de ciudades diferentes antes y después de la limpieza.
    print("Ciudades distintas antes:", registros_ej6["ciudad"].nunique())
    print("Ciudades distintas después:", registros_ej6["ciudad_limpia"].nunique())

    # 2. Cuántos teclados (case=False ignora mayúsculas/minúsculas)
    # Busca la palabra teclado sin distinguir entre mayúsculas y minúsculas y cuenta las coincidencias.
    _n_teclados = registros_ej6["producto"].str.contains("teclado", case=False).sum()
    print("\nNúmero de teclados:", _n_teclados)

    # 3. Convertir a fecha
    # Convierte el texto a datetime indicando el formato exacto de las fechas.
    registros_ej6["fecha_pedido"] = pd.to_datetime(registros_ej6["fecha_pedido"], format="%Y-%m-%d")

    # Muestra el nuevo tipo de dato para comprobar la conversión.
    print("\ndtype de fecha_pedido:", registros_ej6["fecha_pedido"].dtype)

    # 4. Mes y día de la semana (0 = lunes, 6 = domingo)
    # Extrae el mes y el día de la semana desde la columna datetime.
    registros_ej6["mes"] = registros_ej6["fecha_pedido"].dt.month
    registros_ej6["dia_semana"] = registros_ej6["fecha_pedido"].dt.dayofweek
    print("\nTabla actualizada:\n", registros_ej6)

    # 5. Días entre el primero y el último
    # Resta la fecha mínima a la máxima y obtiene la diferencia expresada en días.
    _dias = (registros_ej6["fecha_pedido"].max() - registros_ej6["fecha_pedido"].min()).days
    print("\nDías entre el primer y el último pedido:", _dias)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Por qué conviene convertir las fechas: Al tener tipo datetime64 podemos restar fechas para calcular duraciones, filtrar por rangos temporales, ordenar cronológicamente y extraer atributos como mes o día de la semana con .dt. Como texto no se pueden hacer operaciones temporales de forma fiable.

    - Qué pasaría en un groupby("ciudad") sin limpiar:Variantes de la misma ciudad como "  madrid" y " madrid " o "SEVILLA " y "sevilla" se tratarían como grupos separados, fragmentando los totales y produciendo resultados erróneos.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Faltantes y resúmenes

    ## Ejercicio 7 · Valores faltantes

    *Nivel: medio · Capítulo 1.5 · sección 7*

    Antes de modelar hay que decidir qué hacer con los `NaN`: **dejarlos,
    imputarlos o eliminar** la fila. Trabaja con `pedidos_ej7`, una copia de
    `pedidos`.

    **Se pide:**

    1. Cuenta los faltantes de cada columna y el **porcentaje** de pedidos sin
       edad.
    2. Calcula la media de `edad_cliente` con Pandas y también con
       `.to_numpy().mean()`. Muestra las dos.
    3. Crea `edad_imputada` rellenando los faltantes con la **media**. Compara
       media y desviación de `edad_cliente` y de `edad_imputada`.
    4. Elimina las filas sin edad con `dropna(subset=...)`. Muestra cuántas filas
       quedan y la media de edad.
    5. Decide qué harías y escribe por qué.

    En «Tu respuesta»: justifica tu decisión (¿por qué crees que falta la edad?
    ¿qué pierdes con cada opción?). Explica también por qué las dos medias del
    apartado 2 son distintas.
    """)
    return


@app.cell
def _(pedidos):
    pedidos_ej7 = pedidos.copy()

    # 1. Faltantes por columna y porcentaje
    # Cuenta los valores ausentes de cada columna.
    print("Faltantes por columna:\n", pedidos_ej7.isna().sum())
    # Calcula la proporción de edades ausentes y la expresa como porcentaje.
    _pct_sin_edad = pedidos_ej7["edad_cliente"].isna().mean() * 100
    print(f"\nPorcentaje de pedidos sin edad: {_pct_sin_edad:.2f}%")

    # 2. Media con Pandas y con NumPy
    # Pandas calcula la media ignorando NaN; NumPy recibe el array y propaga los NaN.
    _media_pd = pedidos_ej7["edad_cliente"].mean()
    _media_np = pedidos_ej7["edad_cliente"].to_numpy().mean()
    print(f"\nMedia Pandas: {_media_pd:.2f}")
    print(f"Media NumPy:  {_media_np}")

    # 3. Imputar con la media
    # Rellena las edades ausentes con la media calculada y guarda el resultado en otra columna.
    pedidos_ej7["edad_imputada"] = pedidos_ej7["edad_cliente"].fillna(_media_pd)
    print("\nComparación (media / desv. estándar):")
    # Compara la media y la desviación estándar de los datos originales y los imputados.
    print(f"Original: {pedidos_ej7['edad_cliente'].mean():.2f} / " f"{pedidos_ej7['edad_cliente'].std():.2f}")

    print(f"Imputada: {pedidos_ej7['edad_imputada'].mean():.2f} / " f"{pedidos_ej7['edad_imputada'].std():.2f}")

    # 4. Eliminar las filas sin edad
    # Crea una tabla sin las filas que no tienen edad, sin modificar la original.
    _sin_nulos = pedidos_ej7.dropna(subset=["edad_cliente"])
    # Muestra cuántas filas quedan y la media de edad de las filas conservadas.
    print( f"\nFilas tras dropna: {len(_sin_nulos)} | " f"Media edad: {_sin_nulos['edad_cliente'].mean():.2f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Por qué las dos medias del apartado 2 son distintas: Pandas ignora los NaN por defecto (skipna=True) y calcula la media sobre los 13 valores válidos (35.85). En cambio, mean() de NumPy propaga los NaN, por lo que basta un valor faltante para que el resultado sea nan.

    - Decisión y justificación: La edad probablemente falta porque es un campo opcional al registrarse o en compras como invitado. Con solo 16 pedidos, eliminar filas con dropna nos hace perder el 18.75% de la muestra (3 pedidos enteros con información válida de producto, precio y devolución). Por eso optaría por imputar (con la media o la mediana) asumiendo que reduce artificialmente la desviación estándar, e idealmente añadiendo una columna indicadora de si el dato faltaba.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 8 · Resumir con `groupby`

    *Nivel: medio · Capítulo 1.5 · secciones 8 y 10.1*

    `groupby` reparte las filas en **grupos** (por producto, por canal…) y resume
    cada grupo con una función (`sum`, `mean`, `count`…). La tabla `ventas`
    ya incluye la columna `total`.

    **Se pide:**

    1. Calcula los **ingresos** (suma de `total`) de cada **producto**, de mayor
       a menor.
    2. Para cada **canal**, calcula en una sola tabla el número de pedidos
       (`n_pedidos`) y el total medio (`total_medio`), con `agg` y nombres.
    3. Calcula los ingresos por **ciudad y canal** con `groupby` de dos claves.
    4. Obtén lo mismo con `pivot_table`: ciudades en filas, canales en columnas.
    5. *Ampliación (opcional).* Con `transform`, crea `peso_ciudad` (el total de
       cada pedido dividido por el total de su ciudad) y comprueba que en cada
       ciudad suma 1.

    En «Tu respuesta»: ¿qué producto aporta más ingresos? ¿Qué ciudad vende más
    en tienda? ¿Por qué hay que ser prudente con estas conclusiones?
    """)
    return


@app.cell
def _(pedidos):
    # Datos del ejercicio (no los modifiques)
    ventas = pedidos.assign(total=pedidos["cantidad"] * pedidos["precio_unitario"])

    # 1. Ingresos por producto
    # Agrupa por producto, suma los importes y ordena los ingresos de mayor a menor.
    _ingresos_prod = ventas.groupby("producto")["total"].sum().sort_values(ascending=False)
    print("Ingresos por producto:\n", _ingresos_prod)

    # 2. Pedidos y total medio por canal
    # Agrupa por canal y calcula en una sola operación el número de pedidos y el importe medio.
    _resumen_canal = ventas.groupby("canal").agg(n_pedidos=("id_pedido", "count"), total_medio=("total", "mean"),)
    print("\nResumen por canal:\n", _resumen_canal)

    # 3. Dos claves
    # Agrupa simultáneamente por ciudad y canal y suma el total de cada combinación.
    _ciudad_canal = ventas.groupby(["ciudad", "canal"])["total"].sum()
    print("\nIngresos por ciudad y canal:\n", _ciudad_canal)

    # 4. La misma información como tabla de doble entrada
    # Presenta los ingresos con ciudades como filas y canales como columnas.
    _tabla_pivote = ventas.pivot_table(values="total", index="ciudad",columns="canal", aggfunc="sum",)

    print("\nPivot table:\n", _tabla_pivote)

    # 5. Ampliación (opcional): peso de cada pedido en su ciudad
    # Divide cada pedido entre los ingresos totales de su ciudad para obtener su peso relativo.
    ventas["peso_ciudad"] = ventas["total"] / ventas.groupby("ciudad")["total"].transform("sum")
    # Comprueba que los pesos de los pedidos suman 1 dentro de cada ciudad.
    print("\nSuma de pesos por ciudad:\n", ventas.groupby("ciudad")["peso_ciudad"].sum())
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Producto que aporta más ingresos: Monitor (710 €).

    - Ciudad que vende más en tienda: Valencia (230 €), muy seguida por Sevilla (220 €) y Madrid (210 €).

    - Por qué hay que ser prudente: La tabla solo tiene 16 pedidos en total. Con una muestra tan pequeña, un único pedido de importe alto (como un monitor) cambia por completo el ranking, por lo que no se pueden extraer conclusiones de negocio generalizables.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Combinar y preparar

    ## Ejercicio 9 · Unir tablas con `merge`

    *Nivel: medio · Capítulo 1.5 · sección 9*

    `productos` guarda el **coste** de cada producto. Hay que unirlo a `pedidos`
    por la clave `producto` para calcular márgenes. Fíjate en que **`Hub USB`
    no está** en `productos`.

    **Se pide:**

    1. Comprueba que `producto` es **única** en `productos` (`is_unique`). Une
       con `how="left"` y `validate="many_to_one"` en `pedidos_con_coste`.
       Muestra su `shape` y comprueba que **no** hay más filas que `pedidos`.
    2. Cuenta cuántos pedidos se quedan **sin coste** y de qué producto son.
    3. Repite la unión con `how="inner"`. Muestra el nº de filas y explica qué
       ha pasado con los pedidos del Hub USB.
    4. Crea `margen` = (`precio_unitario` − `coste_unitario`) × `cantidad` en
       `pedidos_con_coste`. Muestra el margen total.
    5. Une `pedidos` con `productos_repetido` (hay un producto duplicado) **sin**
       `validate` y muestra el nº de filas. Repite **con**
       `validate="many_to_one"` dentro de un `try/except pd.errors.MergeError`.
    6. *Ampliación (opcional).* Divide `pedidos` en `pedidos.iloc[:8]` y
       `pedidos.iloc[8:]` y apílalos con `pd.concat(..., ignore_index=True)`.
       Comprueba que la `shape` coincide con la de `pedidos`.

    En «Tu respuesta»: ¿qué diferencia hay entre `left` e `inner`? ¿Por qué
    puede ser peligroso unir con una clave repetida?
    """)
    return


@app.cell
def _(pd, pedidos):
    # Datos del ejercicio (no los modifiques)
    productos = pd.DataFrame(
        {
            "producto": ["Teclado", "Monitor", "Webcam", "Ratón", "Auriculares"],
            "categoria": ["Periféricos", "Pantallas", "Imagen", "Periféricos", "Audio"],
            "coste_unitario": [30.0, 120.0, 40.0, 12.0, 50.0],
        }
    )
    # «Teclado» está repetido por error
    productos_repetido = pd.concat([productos, productos.iloc[[0]]], ignore_index=True)

    # 1. Clave única y unión left
    # Comprueba que cada producto aparece una sola vez en la tabla de costes.
    print("¿'producto' es única en productos?:", productos["producto"].is_unique)
    # Une conservando todos los pedidos y valida la relación muchos a uno.
    pedidos_con_coste = pedidos.merge(productos, on="producto", how="left", validate="many_to_one")

    # Comprueba las dimensiones y que la unión no haya multiplicado ni eliminado pedidos.
    print("shape pedidos_con_coste:", pedidos_con_coste.shape)
    print("¿Mismas filas que pedidos?:", len(pedidos_con_coste) == len(pedidos))

    # 2. Pedidos sin coste
    # Filtra los pedidos cuyo coste no se ha encontrado en la tabla de productos.
    _sin_coste = pedidos_con_coste[pedidos_con_coste["coste_unitario"].isna()]
    print(f"\nPedidos sin coste: {len(_sin_coste)} | Productos: {_sin_coste['producto'].unique()}")

    # 3. Unión inner
    # Repite la unión conservando únicamente los pedidos con coincidencia en productos.
    _inner = pedidos.merge(productos, on="producto", how="inner")
    print("\nFilas con inner:", len(_inner))

    # 4. Margen
    # Calcula el margen total de cada pedido: beneficio por unidad multiplicado por cantidad.
    pedidos_con_coste["margen"] = (pedidos_con_coste["precio_unitario"] - pedidos_con_coste["coste_unitario"]) * pedidos_con_coste["cantidad"]

    print("\nMargen total (€):", pedidos_con_coste["margen"].sum())

    # 5. Clave repetida
    # Realiza la unión sin validar para observar cómo una clave duplicada multiplica filas.
    _merge_mal = pedidos.merge(productos_repetido, on="producto", how="left")
    print("\nFilas con clave repetida (sin validate):", len(_merge_mal))
    # Repite la unión validando la cardinalidad y captura el error si no es muchos a uno.
    try:
        pedidos.merge(productos_repetido, on="producto", how="left", validate="many_to_one")
    except pd.errors.MergeError as _e:
        print("Error capturado con validate:", _e)

    # 6. Ampliación (opcional): concat
    # Divide la tabla en dos partes y las apila conservando un índice nuevo consecutivo.
    _apilado = pd.concat([pedidos.iloc[:8], pedidos.iloc[8:]], ignore_index=True)
    print("\n¿shape de concat coincide con pedidos?:", _apilado.shape == pedidos.shape)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Diferencia entre left e inner: left mantiene todas las filas de pedidos (16) y rellena con NaN las columnas de productos cuando no hay coincidencia (los 2 pedidos de Hub USB). inner descarta las filas sin coincidencia, reduciendo el resultado a 14 filas y eliminando los pedidos de Hub USB.

    - Peligro de unir con una clave repetida: Si la clave está duplicada en la tabla derecha, cada fila coincidente de la izquierda se multiplica (los 3 pedidos de Teclado se duplican y pasamos de 16 a 19 filas) sin lanzar error si no usamos validate="many_to_one". Esto infla silenciosamente los ingresos, márgenes y conteos.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · Del DataFrame a `X` e `y`

    *Nivel: integrador · Capítulo 1.5 · sección 11*

    scikit-learn (Unidad 3) pide una matriz `X` de **características** y un
    vector `y` con el **objetivo**. Vas a preparar los datos para predecir si un
    pedido se **devuelve** (`devuelto`) a partir de la edad del cliente, la
    cantidad y el precio.

    **Se pide**, con `tabla_ej10` (una copia de `pedidos`):

    1. Quédate solo con los pedidos que tienen `edad_cliente` (**filtra
       primero**). Muestra cuántos quedan.
    2. Crea `X` con `edad_cliente`, `cantidad` y `precio_unitario`, e `y` con
       `devuelto`. Muestra sus `shape` y `dtypes`.
    3. Comprueba con `assert` que `X` e `y` tienen las mismas filas, que `X` no
       tiene faltantes y que comparten índice (`X.index.equals(y.index)`).
    4. Muestra qué fracción de pedidos se devuelve (`y.mean()`) y qué
       **porcentaje acertaría** un «modelo» que dijera siempre «no se devuelve».
    5. Convierte `X` e `y` a arrays de NumPy con `.to_numpy()` y muestra su
       `shape` y `dtype`.

    En «Tu respuesta»: ¿por qué **no** sería buena idea usar `total` como
    objetivo? ¿Por qué se filtra **antes** de separar `X` e `y`? ¿Qué te dice el
    apartado 4 sobre cómo evaluar un modelo?
    """)
    return


@app.cell
def _(pedidos):
    # Trabaja con esta copia de pedidos
    tabla_ej10 = pedidos.copy()

    # 1. Filtrar primero para mantener X e y alineados
    # Elimina los pedidos sin edad antes de separar las características del objetivo.
    _filtrada = tabla_ej10.dropna(subset=["edad_cliente"])
    print("Pedidos con edad:", len(_filtrada))

    # 2. X e y
    # X contiene las variables predictoras e y la variable que se quiere predecir.
    X = _filtrada[["edad_cliente", "cantidad", "precio_unitario"]]
    y = _filtrada["devuelto"]
    # Muestra las dimensiones y los tipos de dato de ambas estructuras.
    print("\nX shape:", X.shape, "\nX dtypes:\n", X.dtypes)
    print("\ny shape:", y.shape, "| y dtype:", y.dtype)

    # 3. Comprobaciones de integridad
    # Verifica que X e y tengan el mismo número de registros, que X no tenga nulos
    # y que ambas estructuras conserven exactamente los mismos índices.
    assert len(X) == len(y), "X e y tienen distinto número de filas"
    assert X.isna().sum().sum() == 0, "X contiene valores faltantes"
    assert X.index.equals(y.index), "Los índices de X e y no coinciden"
    print("\nTodas las comprobaciones assert pasaron correctamente.")

    # 4. Referencia (baseline): decir siempre «no se devuelve»
    # La media de una variable binaria representa la fracción de pedidos devueltos.
    _frac_devueltos = y.mean()
    # Calcula el acierto de un modelo trivial que siempre predice que no hay devolución.
    _acierto_baseline = (1 - _frac_devueltos) * 100
    print(f"\nFracción devuelta: {_frac_devueltos:.2%}")
    print(f"Porcentaje de acierto diciendo siempre 'no se devuelve': {_acierto_baseline:.2f}%")

    # 5. A NumPy
    # Convierte las características y el objetivo a arrays para su uso fuera de Pandas.
    _X_np = X.to_numpy()
    _y_np = y.to_numpy()
    print(f"\nX_np -> shape: {_X_np.shape}, dtype: {_X_np.dtype}")
    print(f"y_np -> shape: {_y_np.shape}, dtype: {_y_np.dtype}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    - Por qué no usar total como objetivo: Porque total se obtiene mediante una fórmula exacta y determinista (cantidad x precio_unitario). No tiene sentido entrenar un modelo de Machine Learning para predecir algo que ya se calcula directamente con una multiplicación.

    - Por qué filtrar antes de separar X e y:Para asegurar que ambas estructuras conservan exactamente las mismas filas y el mismo índice. Si filtráramos solo X, quedaría desalineada respecto a y y el entrenamiento fallaría o asociaría etiquetas incorrectas.

    - Qué enseña el apartado 4 sobre cómo evaluar un modelo: Como solo se devuelve el 23.08% de los pedidos, un modelo trivial que prediga siempre «no se devuelve» acierta el 76.92% sin aprender absolutamente nada. Esto demuestra que, ante clases desbalanceadas, la exactitud (accuracy) por sí sola engaña y hay que compararla contra un baseline y usar métricas como precision, recall o F1.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Antes de entregar

    - [ ] He rellenado `alumno` al principio.
    - [ ] No queda ninguna celda con error.
    - [ ] He escrito la respuesta en todas las celdas «Tu respuesta».
    - [ ] No he modificado `pedidos` (he trabajado con `.copy()`).
    - [ ] He comprobado la `shape` de los resultados importantes.
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
