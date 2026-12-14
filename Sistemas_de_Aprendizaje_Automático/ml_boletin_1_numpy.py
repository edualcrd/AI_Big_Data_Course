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
    # Boletín 1 · NumPy: arrays, formas y operaciones

    **Machine Learning · Unidad 1 · Capítulo 1.4**

    Este boletín tiene **10 ejercicios** y sigue el orden del capítulo, con el caso
    conductor de TechShop:

    | Bloque | Ejercicios | Tema |
    |---|---|---|
    | 1 · Forma y tipo | 1 a 3 | dimensiones, `shape`, `dtype`, creación de arrays y construcción de `X` e `y` |
    | 2 · Seleccionar y operar | 4 a 6 | indexación, operaciones vectorizadas y máscaras booleanas |
    | 3 · Estadística y datos incompletos | 7 y 8 | `axis`, orden, percentiles, `NaN`, copias y vistas |
    | 4 · Hacia el modelo | 9 y 10 | *broadcasting*, distancias, simulación reproducible y predicción con `X @ w` |

    La dificultad **sube de forma gradual**: los ejercicios 1 a 3 son básicos y
    el 10 integra casi todo lo anterior.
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

    **Estructura de cada ejercicio.**

    1. Una celda con el **enunciado**.
    2. Una celda de **código** con los datos ya escritos y huecos para tu solución.
       Escribe tu código debajo de cada apartado.
    3. Una celda **«Tu respuesta»**: es texto en Markdown. Haz **doble clic**
       sobre ella para editarla y escribe tu explicación.

    **Reglas de marimo que debes conocer.**

    - En marimo **un nombre solo puede crearse en una celda**: eso incluye
      variables, variables de un `for`, funciones y las importaciones. Si dos
      celdas crean el mismo nombre, marimo marca un error. La solución es usar
      nombres distintos en cada ejercicio o empezar el nombre por `_`
      (`_columna`), que lo deja como privado de esa celda.
    - **No modifiques** los arrays de datos que aparecen al principio de cada
      celda, salvo que el enunciado lo pida. Cuando necesites cambiar uno,
      trabaja sobre una **copia** (`.copy()`).
    - Muestra los resultados con `print()`. Aparecen en la salida de la celda.
    - Las operaciones deben ser **vectorizadas**: sin bucles de Python sobre los
      elementos de un array, salvo que el enunciado lo pida.
    - Cuando el enunciado pida **comprobar** algo, hazlo con `assert` o con
      `np.allclose`; no basta con mirar los números a ojo.
    - La **primera celda** (`import marimo as mo`) es necesaria para que
      funcionen las celdas de texto: no la borres ni la modifiques.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto. Se valora que el
    resultado sea correcto, que el código esté **comentado y sea legible**
    (nombres descriptivos) y que **justifiques** las decisiones en las celdas
    «Tu respuesta». Un resultado correcto sin explicación no obtiene la
    puntuación completa.

    **Un hábito que te ayudará.** Antes de ejecutar una celda, **predice en voz
    alta la `shape`** de cada resultado. Casi todos los errores de NumPy y de
    scikit-learn se resuelven mirando las formas.

    **Entrega.** Guarda el archivo y entrégalo en la tarea correspondiente de Moodle.

    **Ampliaciones.** Los apartados marcados como *Ampliación (opcional)* no son
    necesarios para entregar el boletín.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Importaciones

    No modifiques esta celda salvo para **añadir** importaciones.
    """)
    return


@app.cell
def _():
    import time

    import numpy as np

    return np, time


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Forma y tipo

    ## Ejercicio 1 · Radiografía de arrays

    *Nivel: básico · Capítulo 1.4 · sección 2*

    Antes de que un modelo reciba datos, hay que saber **qué estructura** son:
    ¿un número, una lista, una tabla, un montón de tablas? Para el equipo de
    TechShop se han preparado siete arrays. Antes de ejecutar nada, **intenta
    predecir** su `shape`.

    **Se pide:**

    1. Con un bucle sobre el diccionario `arrays_ej1`, imprime **una línea por
       array** con este formato (con los valores reales):
       `nombre: ndim=…, shape=…, size=…, dtype=…`.
    2. Comprueba con `assert` que `ventas_tensor.size` es igual al producto de los
       números de su `shape` (`4 * 7 * 3`).
    3. Muestra `columna_vector`, `columna_matriz` y `fila_matriz`. Observa que
       los tres contienen números de una sola «línea», pero no son lo mismo.

    En «Tu respuesta»: completa la tabla y contesta las preguntas.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    precio_producto = np.array(24.90)
    visitas_semana = np.array([120, 250, 80, 300])
    tabla_producto = np.array([[120, 4.2], [250, 4.8], [80, 2.5]])
    ventas_tensor = np.zeros((4, 7, 3))  # 4 productos × 7 días × 3 medidas
    columna_vector = tabla_producto[:, 0]
    columna_matriz = tabla_producto[:, [0]]
    fila_matriz = np.array([[1, 2, 3]])

    arrays_ej1 = {
        "precio_producto": precio_producto,
        "visitas_semana": visitas_semana,
        "tabla_producto": tabla_producto,
        "ventas_tensor": ventas_tensor,
        "columna_vector": columna_vector,
        "columna_matriz": columna_matriz,
        "fila_matriz": fila_matriz,
    }

    # 1. Una línea por array
    # Usamos variables con prefijo "_" para que sean privadas de esta celda en Marimo
    for _nombre, _arr in arrays_ej1.items():
        print(f"{_nombre}: ndim={_arr.ndim}, shape={_arr.shape}, size={_arr.size}, dtype={_arr.dtype}")

    # 2. size = producto de los números de shape
    # np.prod multiplica todas las dimensiones de la tupla shape (4 * 7 * 3 = 84)
    assert ventas_tensor.size == np.prod(ventas_tensor.shape)
    assert ventas_tensor.size == 4 * 7 * 3

    # 3. Los tres «de una línea»
    # Aunque guardan 3 números cada uno, su estructura (1D vs 2D columna vs 2D fila) es distinta
    print("\ncolumna_vector (1D):\n", columna_vector)
    print("\ncolumna_matriz (2D, 3x1):\n", columna_matriz)
    print("\nfila_matriz (2D, 1x3):\n", fila_matriz)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Clasifica cada array como **escalar, vector, matriz o tensor** y di en una
    frase qué representa en TechShop:

    | Array | Tipo | Qué representa |
    |---|---|---|
    | `precio_producto` | Escalar | Precio de un producto (24,90 €). |
    | `visitas_semana` | Vector | Visitas en cuatro periodos o productos. |
    | `tabla_producto` | Matriz | Tres productos con sus visitas y valoración. |
    | `ventas_tensor` | Tensor | Cuatro productos, siete días y tres medidas por día. |
    | `columna_vector` | Vector | Visitas de tres productos en una lista 1D. |
    | `columna_matriz` | Matriz | Visitas de tres productos en formato tabla (3x1). |
    | `fila_matriz` | Matriz | Un producto con tres características (1x3). |

    **Preguntas.**

    1. Porque un array de NumPy solo admite un tipo de dato; al haber decimales en la valoración, convierte todo a float64 para no perder precisión.

    2. Pasaría columna_matriz como X porque scikit-learn exige una matriz 2D para las características, y columna_vector como y porque el objetivo debe ser un vector 1D.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · Tipos de datos: ni todo es `float64` ni todo cabe

    *Nivel: básico · Capítulo 1.4 · secciones 3.1 a 3.3*

    Un array guarda **un solo tipo** (`dtype`). Eso lo hace rápido, pero trae dos
    sorpresas: NumPy convierte tipos sin avisar y los enteros pequeños **se
    desbordan** sin dar error.

    **Se pide:**

    1. Crea un array con `mezcla_numeros` y otro con `mezcla_con_texto`. Muestra
       cada array y su `dtype`.
    2. Convierte `valoraciones_decimales` a enteros con `astype(int)` y muestra el
       resultado. Después hazlo **bien**: redondea primero y convierte después.
       Muestra los dos resultados.
    3. Suma `50` a `stock_almacen` (un array de `int8`) y muestra el resultado.
       Después corrige el problema convirtiendo antes a `int64` y vuelve a
       sumar.
    4. Crea con funciones de NumPy (sin escribir los valores a mano) y muestra
       `shape` y `dtype` de cada uno:
       - cinco precios **equiespaciados** de 10 a 50 (ambos incluidos);
       - una matriz de ceros decimales de 3 filas × 4 columnas;
       - la matriz identidad de 3 × 3;
       - los enteros 0, 25, 50 y 75.

    En «Tu respuesta»: explica por qué mezclar un texto convierte todo el array
    en texto, y por qué el apartado 3 es peligroso aunque no dé ningún error.
    Explica también qué error daría `np.zeros(3, 4)` y cómo se escribe bien. (No
    ejecutes esa línea.)
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    mezcla_numeros = [3, 4.5, 7]
    mezcla_con_texto = [3, 4.5, "7"]
    valoraciones_decimales = np.array([4.8, 2.6, 3.9, 4.2])
    stock_almacen = np.array([100, 120, 90], dtype=np.int8)

    # 1. Mezcla de tipos
    # NumPy fuerza un único dtype común: int + float -> float64; números + str -> cadena Unicode (<U32)
    arr_numeros = np.array(mezcla_numeros)
    arr_texto = np.array(mezcla_con_texto)
    print("arr_numeros:", arr_numeros, "| dtype:", arr_numeros.dtype)
    print("arr_texto:", arr_texto, "| dtype:", arr_texto.dtype)

    # 2. Decimales a enteros: truncar frente a redondear
    # astype(int) corta la parte decimal sin redondear (4.8 -> 4)
    val_truncadas = valoraciones_decimales.astype(int)
    # Forma correcta: redondeamos al entero más cercano antes de cambiar el tipo
    val_redondeadas = np.round(valoraciones_decimales).astype(int)
    print("Truncadas con astype(int):", val_truncadas)
    print("Redondeadas y luego int:", val_redondeadas)

    # 3. Desbordamiento
    # int8 solo llega hasta 127; al sumar 50, los valores dan la vuelta a negativos sin avisar
    stock_desbordado = stock_almacen + 50
    # Convertimos primero a int64 para tener margen de sobra antes de sumar
    stock_correcto = stock_almacen.astype(np.int64) + 50
    print("Desbordado (int8 + 50):", stock_desbordado, "| dtype:", stock_desbordado.dtype)
    print("Corregido (int64 + 50):", stock_correcto, "| dtype:", stock_correcto.dtype)

    # 4. Funciones de creación
    # linspace incluye ambos extremos y calcula automáticamente el paso entre los 5 valores
    precios_equi = np.linspace(10, 50, 5)
    # zeros recibe la forma como una tupla (filas, columnas)
    matriz_ceros = np.zeros((3, 4), dtype=float)
    # eye(3) genera la matriz identidad cuadrada de 3x3 (unos en la diagonal)
    matriz_identidad = np.eye(3)
    # arange excluye el límite superior (100), por lo que genera 0, 25, 50 y 75
    enteros_salto = np.arange(0, 100, 25)

    for _nom, _a in [
        ("precios_equi", precios_equi),
        ("matriz_ceros", matriz_ceros),
        ("matriz_identidad", matriz_identidad),
        ("enteros_salto", enteros_salto),
    ]:
        print(f"{_nom}: shape={_a.shape}, dtype={_a.dtype}\n{_a}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Mezcla con texto: NumPy exige un único dtype para todo el array; como un número puede pasarse a texto pero no siempre al revés, convierte todo a cadenas.
    Peligro del apartado 3: int8 solo llega hasta 127 y al superarlo se desborda a números negativos sin dar error, corrompiendo los datos en silencio.
    np.zeros(3, 4): Da TypeError porque el segundo argumento es el dtype, no las columnas. Se escribe pasando una tupla: np.zeros((3, 4)).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · Construir `X` e `y`

    *Nivel: básico · Capítulo 1.4 · secciones 4 y 5*

    scikit-learn (Unidad 3) exige que las características sean una **matriz `X` de
    forma `(n, p)`** (`n` observaciones, `p` características) y el objetivo, un
    **vector `y` de forma `(n,)`**. Casi todos los errores de principiante son de
    forma. Vas a prepararlas a mano.

    **Se pide:**

    1. Construye `X` con `np.column_stack` a partir de `visitas`, `valoraciones` y
       `precios`, e `y` a partir de `unidades`. Muestra `shape` y `dtype` de cada
       uno. Comprueba con `assert` que `X` es 2D, que `y` es 1D y que tienen el
       **mismo número de filas**.
    2. Prepara una `X` con **una sola característica** (solo `visitas`) de forma
       `(8, 1)` de dos maneras distintas. Muestra también `visitas` tal cual y
       `visitas.reshape(1, -1)`, y escribe sus tres `shape`.
    3. `tensor_ventas` guarda, para cada uno de los 8 productos, 7 días × 2 medidas
       (unidades y devoluciones). Conviértelo en una **matriz con una fila por
       producto** usando `reshape` y el comodín `-1`. Comprueba con
       `np.array_equal` que la fila 0 de la matriz es `tensor_ventas[0].ravel()`.
    4. Haz ahora `tensor_ventas.reshape(7, -1)`. Muestra su `shape` y comprueba (de
       nuevo con `np.array_equal`) si su fila 0 coincide con
       `tensor_ventas[0].ravel()`.

    En «Tu respuesta»: ¿qué mensaje daría scikit-learn si le pasaras `visitas`
    de forma `(8,)` como `X`, y cómo se arregla? ¿Por qué el apartado 4 **no da
    error** aunque esté mal?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    visitas = np.array([120, 250, 80, 300, 170, 210, 95, 140])
    valoraciones = np.array([4.2, 4.8, 2.5, 4.9, 3.1, 4.4, 3.6, 3.9])
    precios = np.array([43.96, 186.45, 59.90, 312.00, 27.50, 94.38, 120.00, 35.25])
    unidades = np.array([90, 150, 40, 210, 100, 130, 55, 85])
    # (producto, día, medida): números consecutivos para poder ver el orden
    tensor_ventas = np.arange(8 * 7 * 2).reshape(8, 7, 2)

    # 1. X e y
    # column_stack apila vectores 1D como columnas para formar la matriz de características (n, p)
    X_ej3 = np.column_stack([visitas, valoraciones, precios])
    # Copiamos unidades para no referenciar directamente el array original
    y_ej3 = unidades.copy()
    print(f"X_ej3: shape={X_ej3.shape}, dtype={X_ej3.dtype}")
    print(f"y_ej3: shape={y_ej3.shape}, dtype={y_ej3.dtype}")

    # Comprobamos los requisitos de forma que exige scikit-learn: X 2D, y 1D y mismas filas
    assert X_ej3.ndim == 2
    assert y_ej3.ndim == 1
    assert X_ej3.shape[0] == y_ej3.shape[0]

    # 2. Una sola característica
    # Dos formas equivalentes de pasar de (8,) a matriz columna (8, 1)
    X_visitas_reshape = visitas.reshape(-1, 1)  # -1 calcula automáticamente las 8 filas
    X_visitas_newaxis = visitas[:, np.newaxis]  # añade un eje nuevo en las columnas
    # reshape(1, -1) crea una sola fila con 8 columnas (1 observación de 8 características)
    visitas_fila = visitas.reshape(1, -1)

    print("visitas.shape:", visitas.shape)
    print("X_visitas_reshape.shape:", X_visitas_reshape.shape)
    print("X_visitas_newaxis.shape:", X_visitas_newaxis.shape)
    print("visitas_fila.shape:", visitas_fila.shape)

    # 3. De tensor a matriz, una fila por producto
    # Fijamos 8 filas (productos) y dejamos que -1 aplane los 7 días × 2 medidas en 14 columnas
    matriz_ventas_ok = tensor_ventas.reshape(8, -1)
    print("matriz_ventas_ok.shape:", matriz_ventas_ok.shape)
    # Verificamos que la fila 0 contiene exactamente los datos aplanados del producto 0
    assert np.array_equal(matriz_ventas_ok[0], tensor_ventas[0].ravel())

    # 4. El reshape que no avisa
    # Como 112 elementos son divisibles entre 7, NumPy crea (7, 16) sin error, pero mezcla productos
    matriz_ventas_mal = tensor_ventas.reshape(7, -1)
    print("matriz_ventas_mal.shape:", matriz_ventas_mal.shape)
    print("¿Coincide la fila 0 con el producto 0?:", np.array_equal(matriz_ventas_mal[0], tensor_ventas[0].ravel()))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    scikit-learn daría un ValueError avisando de que esperaba un array 2D y recibió uno 1D. Se arregla con visitas.reshape(-1, 1) o visitas[:, np.newaxis].
    El apartado 4 no da error porque 112 elementos son divisibles entre 7 (forma 7x16), pero está mal porque mezcla días y medidas de productos distintos en cada fila.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Seleccionar y operar

    ## Ejercicio 4 · Elegir datos con índices y *slicing*

    *Nivel: medio · Capítulo 1.4 · sección 6*

    La matriz `unidades_mensuales` guarda las unidades vendidas por TechShop:
    **una fila por producto** y **una columna por mes** (de enero a junio). Los
    nombres de los productos están en el vector `productos_nombres`, en el mismo
    orden que las filas.

    **Se pide**, con índices (sin bucles):

    1. Muestra las ventas del **monitor en marzo**, las ventas de **todos los
       productos en junio** (última columna, con índice negativo) y la **fila
       completa del portátil**.
    2. Con *slicing*, muestra la submatriz de los **tres primeros productos** y
       los **tres últimos meses**, y la de **todos los productos en los meses
       alternos** (enero, marzo y mayo). Escribe la `shape` de cada una.
    3. Con una **lista de índices**, muestra las ventas completas de teclado, hub
       y ratón (filas 0, 4 y 5) y, usando la misma lista, sus nombres.
    4. Trabajando sobre una **copia**, corrige los datos: el hub vendió **240** en
       abril (no 230) y el portátil vendió **24** en enero (no 20). Muestra las
       dos filas corregidas y comprueba que `unidades_mensuales` **no ha
       cambiado**.
    5. Muestra la `shape` de `unidades_mensuales[:, 1]`, de
       `unidades_mensuales[:, [1]]`, de `unidades_mensuales[1]` y de
       `unidades_mensuales[1:2]`.

    En «Tu respuesta»: ¿incluye `unidades_mensuales[1:4]` la fila 4? ¿Qué
    diferencia hay entre `[:, 1]` y `[:, [1]]`, y cuándo necesitarías cada una?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    productos_nombres = np.array(["teclado", "monitor", "webcam", "portátil", "hub", "ratón"])
    #                              ene  feb  mar  abr  may  jun
    unidades_mensuales = np.array([
        [120, 135, 150, 110, 160, 180],   # teclado
        [ 40,  38,  45,  50,  52,  60],   # monitor
        [ 75,  80,  70,  95,  90, 100],   # webcam
        [ 20,  25,  22,  30,  28,  35],   # portátil
        [200, 190, 210, 230, 220, 250],   # hub
        [150, 160, 155, 170, 185, 190],   # ratón
    ])

    # 1. Elementos, columna y fila
    # Fila 1 = monitor, columna 2 = marzo
    print("Monitor en marzo:", unidades_mensuales[1, 2])
    # ":" selecciona todas las filas; "-1" selecciona la última columna (junio)
    print("Todos los productos en junio:", unidades_mensuales[:, -1])
    # Un único índice devuelve la fila completa (fila 3 = portátil)
    print("Fila completa del portátil:", unidades_mensuales[3])

    # 2. Submatrices con slicing
    # ":3" toma filas 0, 1 y 2; "-3:" toma las tres últimas columnas (abr, may, jun)
    sub_3x3 = unidades_mensuales[:3, -3:]
    # "::2" recorre las columnas de principio a fin con paso 2 (ene, mar, may)
    sub_alternos = unidades_mensuales[:, ::2]
    print("Tres primeros productos × tres últimos meses (shape =", sub_3x3.shape, "):\n", sub_3x3)
    print("Meses alternos ene/mar/may (shape =", sub_alternos.shape, "):\n", sub_alternos)

    # 3. Lista de índices
    # Indexación avanzada (fancy indexing): reutilizamos la misma lista para mantener nombres y datos alineados
    indices_sel = [0, 4, 5]
    print("Productos seleccionados:", productos_nombres[indices_sel])
    print("Ventas seleccionadas:\n", unidades_mensuales[indices_sel])

    # 4. Corregir sobre una copia
    # Trabajamos sobre .copy() para proteger el array original de modificaciones
    unidades_corregidas = unidades_mensuales.copy()
    unidades_corregidas[4, 3] = 240  # fila 4 (hub), columna 3 (abril)
    unidades_corregidas[3, 0] = 24   # fila 3 (portátil), columna 0 (enero)
    print("Portátil corregido:", unidades_corregidas[3])
    print("Hub corregido:", unidades_corregidas[4])
    # Comprobamos que los datos originales siguen intactos
    assert unidades_mensuales[4, 3] == 230 and unidades_mensuales[3, 0] == 20

    # 5. Formas
    # Indexar con entero reduce dimensión; indexar con lista o slice mantiene las 2 dimensiones
    print("[:, 1]   ->", unidades_mensuales[:, 1].shape)
    print("[:, [1]] ->", unidades_mensuales[:, [1]].shape)
    print("[1]      ->", unidades_mensuales[1].shape)
    print("[1:2]    ->", unidades_mensuales[1:2].shape)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    unidades_mensuales[1:4] no incluye la fila 4 porque en Python el límite superior del slicing es exclusivo (devuelve filas 1, 2 y 3).
    [:, 1] devuelve un vector 1D de forma (6,) (útil para y o cálculos simples), mientras que [:, [1]] mantiene las 2 dimensiones con forma (6, 1) (necesario para X en scikit-learn o broadcasting).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Operaciones vectorizadas y rendimiento

    *Nivel: medio · Capítulo 1.4 · secciones 1 y 7*

    Vectorizar es aplicar una operación a **todo el array a la vez**, sin bucle de
    Python. Es más corto, más legible y mucho más rápido. Lo comprobarás con tus
    propias medidas.

    **Se pide**, sin bucles en los apartados 1 a 3:

    1. Con los arrays `precios_prod`, `costes_prod` y `unidades_prod`, calcula:
       - `importes`: el importe vendido de cada producto;
       - `precios_iva`: el precio con un 21 % de IVA, redondeado a 2 decimales;
       - `margen_pct`: el margen sobre el precio, en porcentaje y con 1 decimal
         (`(precio − coste) / precio · 100`).
       Muestra los tres.
    2. Los descuentos que han pedido los comerciales están en `descuentos_pedidos`
       (en %). La política de TechShop **no permite más de un 30 %**: usa
       `np.clip` para limitarlos (y que ninguno sea negativo). Calcula también el
       `np.log` de los `importes`, redondeado a 2 decimales. Muestra ambos.
    3. Calcula el importe con IVA de dos formas: `(precios_prod * 1.21) *
       unidades_prod` y `precios_prod * (unidades_prod * 1.21)`. Compara los dos
       resultados primero con `==` (usa `.all()`) y después con `np.allclose`.
       Muestra qué elementos difieren con `==`.
    4. **Rendimiento.** Con `precios_millon` (un millón de precios) y su versión en
       lista `lista_millon`, calcula el precio con IVA (×1.21) de dos formas:
       con una *list comprehension* y con una operación vectorizada. Mide el
       tiempo de cada una con `time.perf_counter()` y muestra los dos tiempos en
       milisegundos y cuántas veces es más rápida la de NumPy. Comprueba con
       `np.allclose` que los dos resultados coinciden.

    En «Tu respuesta»: ¿por qué la versión de NumPy es más rápida? ¿Por qué
    `==` falla en el apartado 3 aunque las dos fórmulas sean matemáticamente
    iguales? Y ¿en qué situación **no** compensa vectorizar?
    """)
    return


@app.cell
def _(np, time):
    # Datos del ejercicio (no los modifiques)
    precios_prod = np.array([43.96, 186.45, 59.90, 312.00, 27.50, 94.38])
    costes_prod = np.array([30.00, 140.00, 41.50, 250.00, 18.20, 70.00])
    unidades_prod = np.array([90, 150, 40, 210, 100, 130])
    descuentos_pedidos = np.array([5, 12, 40, 0, 22, 35])
    precios_millon = np.random.default_rng(0).uniform(5, 500, size=1_000_000)
    lista_millon = precios_millon.tolist()

    # 1. Importes, precio con IVA y margen
    # Todas las operaciones se aplican elemento a elemento sobre todo el array a la vez
    importes = precios_prod * unidades_prod
    precios_iva = np.round(precios_prod * 1.21, 2)
    margen_pct = np.round((precios_prod - costes_prod) / precios_prod * 100, 1)
    print("Importes:", importes)
    print("Precios con IVA:", precios_iva)
    print("Margen (%):", margen_pct)

    # 2. Limitar descuentos y logaritmo
    # np.clip recorta los valores al intervalo [0, 30] sin necesidad de condicionales
    descuentos_limitados = np.clip(descuentos_pedidos, 0, 30)
    # np.log aplica el logaritmo neperiano de forma vectorizada
    log_importes = np.round(np.log(importes), 2)
    print("Descuentos limitados:", descuentos_limitados)
    print("Logaritmo de importes:", log_importes)

    # 3. Comparar decimales
    # Cambiamos el orden de las multiplicaciones para comprobar los redondeos de coma flotante
    imp_iva_a = (precios_prod * 1.21) * unidades_prod
    imp_iva_b = precios_prod * (unidades_prod * 1.21)
    print("¿Iguales con == (.all())?:", (imp_iva_a == imp_iva_b).all())
    # np.allclose compara teniendo en cuenta una tolerancia numérica muy pequeña
    print("¿Iguales con np.allclose?:", np.allclose(imp_iva_a, imp_iva_b))
    # flatnonzero devuelve los índices donde la comparación exacta falla
    print("Posiciones que difieren con ==:", np.flatnonzero(imp_iva_a != imp_iva_b))

    # 4. Bucle frente a vectorización
    # Medimos primero la list comprehension de Python sobre 1 millón de elementos
    _t0 = time.perf_counter()
    res_lista = [p * 1.21 for p in lista_millon]
    _t1 = time.perf_counter()

    # Medimos ahora la multiplicación vectorizada en NumPy
    res_numpy = precios_millon * 1.21
    _t2 = time.perf_counter()

    # Pasamos los tiempos de segundos a milisegundos
    ms_lista = (_t1 - _t0) * 1000
    ms_numpy = (_t2 - _t1) * 1000
    print(f"List comprehension: {ms_lista:.2f} ms")
    print(f"NumPy vectorizado:  {ms_numpy:.2f} ms")
    print(f"Aceleración:        {ms_lista / ms_numpy:.1f}x más rápido")
    # Verificamos que ambos métodos producen los mismos resultados
    assert np.allclose(res_lista, res_numpy)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    NumPy es más rápido porque guarda los datos contiguos en memoria y ejecuta los bucles compilados en C en lugar de interpretados en Python.
    == falla por diferencias mínimas de redondeo en coma flotante al cambiar el orden de las multiplicaciones.
    No compensa vectorizar con muy pocos datos, cuando cada paso depende secuencialmente del anterior o si genera matrices intermedias que agotan la RAM.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 6 · Máscaras booleanas: filtrar, contar y modificar

    *Nivel: medio · Capítulo 1.4 · sección 8*

    Una **máscara** es un array de `True`/`False` que se usa para seleccionar los
    elementos que cumplen una condición. Es la herramienta con la que filtrarás
    observaciones en todo el curso. Aquí tienes 40 productos con sus visitas,
    valoración y unidades vendidas. Cuidado: la captura de valoraciones tiene
    **errores** (valores mayores que 5).

    **Se pide:**

    1. Crea la máscara `populares` (más de **250 visitas**). Muestra cuántos
       productos hay y qué porcentaje del catálogo representan (con un decimal),
       **sin bucles**: usa las propiedades de la máscara.
    2. Crea la máscara `trampa`: populares **y** con valoración **menor que 3.0**
       (mucho tráfico, mala reputación). Muestra cuántos son y las **posiciones**
       en que están (`np.flatnonzero`).
    3. Filtra **`X` e `y` con la misma máscara** `populares` y comprueba con
       `assert` que siguen alineadas. Muestra las unidades medias de los
       populares y del resto (`~populares`), con un decimal.
    4. Cuenta cuántas valoraciones son **mayores que 5**. Sobre una **copia** de
       las valoraciones, ponlas a `5.0` modificando con la máscara y comprueba
       que el máximo es ahora `5.0` y que el array original no ha cambiado.
    5. Con `np.where`, crea un vector de etiquetas: `"alta"` si las unidades
       superan la **mediana** de las unidades y `"baja"` en caso contrario.
       Muestra cuántas de cada tipo hay.

    En «Tu respuesta»: ¿por qué `(visitas_cat > 250) and (valoraciones_cat < 3.0)` da error y
    cómo se escribe bien? ¿Qué ocurriría si filtraras `X` pero no `y`?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    _rng = np.random.default_rng(11)
    visitas_cat = _rng.integers(50, 400, size=40)
    valoraciones_cat = np.round(_rng.uniform(2.0, 5.0, size=40), 1)
    unidades_cat = np.round(0.25 * visitas_cat + 12 * valoraciones_cat + _rng.normal(0, 8, size=40)).astype(int)
    valoraciones_cat[[5, 17, 30]] = [5.7, 6.2, 5.3]   # errores de captura
    X_cat = np.column_stack([visitas_cat, valoraciones_cat])
    y_cat = unidades_cat

    # 1. Populares
    # La comparación genera un array booleano; en NumPy True=1 y False=0
    populares = visitas_cat > 250
    # sum() cuenta cuántos True hay; mean() devuelve la proporción (entre 0 y 1)
    print(f"Productos populares: {populares.sum()} ({populares.mean() * 100:.1f}%)")

    # 2. Mucho tráfico y mala valoración
    # Combinamos dos condiciones con el operador bit a bit "&" y paréntesis obligatorios
    trampa = populares & (valoraciones_cat < 3.0)
    # flatnonzero devuelve las posiciones (índices) donde la máscara es True
    print(f"Productos trampa: {trampa.sum()} | posiciones: {np.flatnonzero(trampa)}")

    # 3. Filtrar X e y con la misma máscara
    # Aplicar exactamente la misma máscara garantiza que cada fila de X sigue correspondiendo a su y
    X_pop = X_cat[populares]
    y_pop = y_cat[populares]
    assert X_pop.shape[0] == y_pop.shape[0]
    # "~populares" niega la máscara para seleccionar el resto de productos
    print(f"Unidades medias -> populares: {y_pop.mean():.1f} | resto: {y_cat[~populares].mean():.1f}")

    # 4. Corregir valoraciones fuera de rango en una copia
    fuera_rango = valoraciones_cat > 5.0
    print("Valoraciones mayores que 5:", fuera_rango.sum())
    # Creamos una copia y sobrescribimos solo las posiciones marcadas como True
    valoraciones_limpias = valoraciones_cat.copy()
    valoraciones_limpias[fuera_rango] = 5.0
    # Comprobamos la corrección y que el array original no se ha alterado
    assert valoraciones_limpias.max() == 5.0
    assert valoraciones_cat.max() > 5.0

    # 5. Etiquetas con np.where
    # np.where(condición, valor_si_True, valor_si_False) actúa como un if/else vectorizado
    etiquetas_ventas = np.where(unidades_cat > np.median(unidades_cat), "alta", "baja")
    print(f"Etiquetas -> alta: {(etiquetas_ventas == 'alta').sum()} | baja: {(etiquetas_ventas == 'baja').sum()}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    and falla con ValueError porque espera un único booleano, no un array. Se escribe con & y paréntesis: (visitas_cat > 250) & (valoraciones_cat < 3.0).
    Si filtras X pero no y, se rompe la alineación: tendrán distinto número de filas o emparejarán cada producto con ventas que no son suyas.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Estadística y datos incompletos

    ## Ejercicio 7 · Estadísticas por eje, orden y percentiles

    *Nivel: medio · Capítulo 1.4 · sección 9*

    La matriz `ventas_semana` recoge las ventas diarias (en €) de cinco categorías
    de TechShop durante una semana: **una fila por categoría** y **una columna por
    día** (de lunes a domingo).

    **Se pide:**

    1. Calcula el total y la media de **toda** la matriz; la media **por
       categoría** (una por fila) y la media **por día** (una por columna).
       Muestra cada resultado con su `shape` y redondea las medias a 1 decimal.
    2. Con `argmax` y `argmin`, muestra el **nombre de la categoría** con más
       ventas totales y el **nombre del día** con menos ventas totales.
    3. Muestra un **ranking** de las categorías de mayor a menor ventas totales,
       con su total (usa `argsort`).
    4. Calcula con `np.percentile` el primer cuartil (25), el tercer cuartil (75) y
       el rango intercuartílico (`IQR = Q3 − Q1`) de **todos los valores** de la
       matriz. Un valor es *atípico* si queda fuera del intervalo
       `[Q1 − 1.5 · IQR, Q3 + 1.5 · IQR]`. Muestra **ambos umbrales** y, con
       `np.where(máscara)`, la categoría y el día de cada valor atípico (combina
       las dos condiciones con `|`).
    5. Calcula con `np.corrcoef` la correlación entre las ventas diarias de
       *Audio* y de *Periféricos* (con 2 decimales), y el acumulado semanal
       (`np.cumsum`) de *Portátiles*.

    En «Tu respuesta»: ¿qué forma tiene el resultado de `axis=0` y el de
    `axis=1`, y cuál de las dos «hace desaparecer» las columnas? Mira los valores
    atípicos del apartado 4: ¿es razonable llamarlos así? ¿Qué cambiarías en el
    cálculo? ¿Tiene sentido el umbral inferior con ventas? Y, sobre la correlación del apartado 5: ¿significa que vender audio
    **hace** vender periféricos?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    categorias = np.array(["Audio", "Periféricos", "Monitores", "Portátiles", "Accesorios"])
    dias = np.array(["lun", "mar", "mié", "jue", "vie", "sáb", "dom"])
    ventas_semana = np.array([
        [ 820,  760,  910,  880, 1450, 1620, 1100],   # Audio
        [ 640,  700,  655,  690,  980, 1210,  890],   # Periféricos
        [1900, 2100, 1850, 2000, 2300, 3900, 1500],   # Monitores
        [4200, 3900, 4500, 4100, 5200, 5600, 2800],   # Portátiles
        [ 310,  295,  330,  305,  520,  610,  480],   # Accesorios
    ])

    # 1. Resúmenes globales y por eje
    # Sin axis, la operación resume todos los elementos de la matriz en un único escalar
    total_global = ventas_semana.sum()
    media_global = ventas_semana.mean()
    # axis=1 recorre las columnas (días) para dar un valor por cada fila (categoría)
    media_cat = ventas_semana.mean(axis=1)
    # axis=0 recorre las filas (categorías) para dar un valor por cada columna (día)
    media_dia = ventas_semana.mean(axis=0)

    print(f"Total global: {total_global} € | Media global: {media_global:.1f} €")
    print(f"Media por categoría (shape={media_cat.shape}): {np.round(media_cat, 1)}")
    print(f"Media por día (shape={media_dia.shape}): {np.round(media_dia, 1)}")

    # 2. Categoría con más ventas y día con menos
    totales_cat = ventas_semana.sum(axis=1)
    totales_dia = ventas_semana.sum(axis=0)
    # argmax/argmin devuelven el índice del extremo, que usamos para indexar los nombres
    print("Categoría con más ventas:", categorias[np.argmax(totales_cat)])
    print("Día con menos ventas:", dias[np.argmin(totales_dia)])

    # 3. Ranking de categorías
    # argsort ordena de menor a mayor; [::-1] invierte el orden para obtener de mayor a menor
    orden_cat = np.argsort(totales_cat)[::-1]
    print("Ranking de categorías (mayor a menor):")
    for _i in orden_cat:
        print(f"  {categorias[_i]}: {totales_cat[_i]} €")

    # 4. Cuartiles y valores atípicos
    # Calculamos Q1 (percentil 25) y Q3 (percentil 75) sobre toda la matriz aplanada
    q1, q3 = np.percentile(ventas_semana, [25, 75])
    iqr = q3 - q1
    umbral_inf = q1 - 1.5 * iqr
    umbral_sup = q3 + 1.5 * iqr
    print(f"Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}")
    print(f"Umbral inferior: {umbral_inf:.2f} € | Umbral superior: {umbral_sup:.2f} €")

    # Un valor es atípico si cae por debajo del umbral inferior O ("|") por encima del superior
    mascara_atipicos = (ventas_semana < umbral_inf) | (ventas_semana > umbral_sup)
    # np.where con un solo argumento devuelve las coordenadas (filas, columnas) de los True
    filas_at, cols_at = np.where(mascara_atipicos)
    print("Valores atípicos detectados:")
    for _f, _c in zip(filas_at, cols_at):
        print(f"  {categorias[_f]} - {dias[_c]}: {ventas_semana[_f, _c]} €")

    # 5. Correlación y acumulado
    # corrcoef devuelve una matriz 2x2; el elemento [0, 1] es la correlación entre las dos series
    corr_audio_perif = np.corrcoef(ventas_semana[0], ventas_semana[1])[0, 1]
    # cumsum acumula las ventas día a día a lo largo de la semana (fila 3 = Portátiles)
    acum_portatiles = np.cumsum(ventas_semana[3])
    print(f"Correlación Audio vs Periféricos: {corr_audio_perif:.2f}")
    print("Acumulado semanal de Portátiles:", acum_portatiles)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    axis=0 devuelve forma (7,) (colapsa filas) y axis=1 devuelve forma (5,) (hace desaparecer las columnas).
    No es razonable llamar atípicos a esos valores de Portátiles: son normales en su categoría y solo destacan por mezclar categorías de escalas muy distintas; habría que calcular el IQR por categoría (axis=1). Además, el umbral inferior negativo no tiene sentido porque no existen ventas negativas.
    La correlación de 0.96 no implica causalidad: ambas categorías suben los mismos días por un factor externo común (el fin de semana).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 8 · Valores faltantes, copias y vistas

    *Nivel: medio-alto · Capítulo 1.4 · secciones 10 y 13*

    En datos reales faltan valores. En NumPy un decimal faltante es `np.nan`, y
    tiene dos propiedades molestas: **contagia** a las operaciones y **no se
    puede buscar con `==`**. Además, algunas operaciones de NumPy devuelven una
    **vista** (comparte memoria con el original) y no una copia, así que
    modificarla altera los datos de partida. Aquí tienes `X_nan` (visitas y
    valoración) e `y_nan`; a dos productos les falta la valoración.

    **Se pide:**

    1. Muestra la media de `valoraciones_nan` con `mean()` y con `np.nanmean`;
       cuántos `NaN` hay (con `np.isnan`) y el resultado de
       `(valoraciones_nan == np.nan).sum()`.
    2. **Opción A, eliminar.** Crea `X_sin_nan` e `y_sin_nan` quitando las
       observaciones con valoración faltante, **manteniéndolas alineadas**.
       Muestra sus `shape` y comprueba con `assert` que no queda ningún `NaN` y
       que `X_sin_nan` e `y_sin_nan` tienen el mismo número de filas.
    3. **Opción B, imputar.** En una **copia** de `X_nan`, sustituye los `NaN` de
       la valoración por la **mediana** (`np.nanmedian`) de esa columna. Muestra
       la mediana usada, cuántos `NaN` quedan en la copia y cuántos en el
       original.
    4. La función `imputar_con_media` la ha escrito un compañero. Llámala con una
       **copia** de `valoraciones_nan` y comprueba cuántos `NaN` tiene esa copia
       **después** de la llamada. Escribe después `imputar_con_media_segura`, que
       haga lo mismo pero **no modifique** el array que recibe, y demuestra con
       una copia que el argumento conserva sus `NaN` y que el resultado no
       comparte memoria con él (`np.shares_memory`).
    5. Sobre una copia de trabajo de `valoraciones_nan`, crea `vista_cinco =
       copia[:5]` y `seleccion = copia[copia > 4]`. Muestra si cada una tiene
       como `.base` la copia (`.base is copia`). Después pon `vista_cinco[0] =
       0.0` y muestra `copia[0]`.

    En «Tu respuesta»: ¿eliminar o imputar? Justifica tu decisión para este caso
    (2 de 10 observaciones) y di qué riesgo tiene cada opción. Explica por qué la
    función del compañero es peligrosa.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    visitas_nan = np.array([120, 250, 80, 300, 170, 210, 95, 140, 60, 330])
    valoraciones_nan = np.array([4.2, np.nan, 3.1, 4.8, 2.5, np.nan, 3.9, 4.4, 3.6, 4.9])
    unidades_nan = np.array([90, 150, 40, 210, 100, 130, 55, 85, 30, 220])
    X_nan = np.column_stack([visitas_nan, valoraciones_nan])
    y_nan = unidades_nan


    def imputar_con_media(columna):
        """Versión del compañero: rellena los NaN con la media de la columna."""
        columna[np.isnan(columna)] = np.nanmean(columna)
        return columna


    # 1. El contagio de NaN
    # mean() se contagia y devuelve nan; nanmean() ignora los valores faltantes
    print("mean():", valoraciones_nan.mean())
    print("nanmean():", np.nanmean(valoraciones_nan))
    # Forma correcta de detectar NaN: np.isnan()
    print("Número de NaN con np.isnan:", np.isnan(valoraciones_nan).sum())
    # Por definición IEEE 754, NaN != NaN, así que "== np.nan" siempre devuelve 0
    print("Resultado de (valoraciones_nan == np.nan).sum():", (valoraciones_nan == np.nan).sum())

    # 2. Opción A: eliminar, manteniendo X e y alineadas
    # Seleccionamos las filas donde la columna 1 (valoraciones) NO es NaN
    mascara_validos = ~np.isnan(X_nan[:, 1])
    X_sin_nan = X_nan[mascara_validos]
    y_sin_nan = y_nan[mascara_validos]
    print(f"X_sin_nan.shape: {X_sin_nan.shape} | y_sin_nan.shape: {y_sin_nan.shape}")
    # Comprobamos limpieza total y alineación de filas
    assert not np.isnan(X_sin_nan).any()
    assert X_sin_nan.shape[0] == y_sin_nan.shape[0]

    # 3. Opción B: imputar la mediana en una copia
    # Trabajamos sobre una copia para no alterar X_nan
    X_imputado = X_nan.copy()
    mediana_val = np.nanmedian(X_imputado[:, 1])
    # Sustituimos solo las posiciones NaN de la columna 1 por la mediana calculada
    X_imputado[np.isnan(X_imputado[:, 1]), 1] = mediana_val
    print(f"Mediana usada: {mediana_val}")
    print(f"NaN en copia: {np.isnan(X_imputado).sum()} | NaN en original: {np.isnan(X_nan).sum()}")

    # 4. La función del compañero y la versión segura
    # Comprobamos que la función del compañero muta el argumento original (efecto secundario)
    copia_comp = valoraciones_nan.copy()
    _res_comp = imputar_con_media(copia_comp)
    print("NaN en la copia tras imputar_con_media:", np.isnan(copia_comp).sum())

    def imputar_con_media_segura(columna):
        """Rellena los NaN con la media trabajando sobre una copia para no mutar la entrada."""
        _copia = columna.copy()
        _copia[np.isnan(_copia)] = np.nanmean(_copia)
        return _copia

    copia_entrada = valoraciones_nan.copy()
    res_seguro = imputar_con_media_segura(copia_entrada)
    print("NaN en entrada tras versión segura:", np.isnan(copia_entrada).sum())
    print("NaN en resultado seguro:", np.isnan(res_seguro).sum())
    # shares_memory confirma que ambos arrays ocupan zonas independientes en RAM
    print("¿Comparten memoria?:", np.shares_memory(copia_entrada, res_seguro))

    # 5. Vista o copia
    copia_trabajo = valoraciones_nan.copy()
    # El slicing básico devuelve una VISTA (comparte memoria con copia_trabajo)
    vista_cinco = copia_trabajo[:5]
    # El filtrado con máscara booleana devuelve siempre una COPIA independiente
    seleccion = copia_trabajo[copia_trabajo > 4]
    print("vista_cinco.base is copia_trabajo:", vista_cinco.base is copia_trabajo)
    print("seleccion.base is copia_trabajo:", seleccion.base is copia_trabajo)

    # Al modificar la vista, el cambio se refleja automáticamente en el array base
    vista_cinco[0] = 0.0
    print("copia_trabajo[0] tras modificar vista_cinco[0]:", copia_trabajo[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Con solo 10 datos conviene imputar con la mediana. Eliminar hace perder el 20 % del dataset y puede sesgarlo; imputar inventa datos y reduce la varianza real.
    La función del compañero es peligrosa porque modifica el array original en el sitio (sin .copy()), alterando datos fuera de la función sin avisar.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Hacia el modelo

    ## Ejercicio 9 · *Broadcasting*: estandarizar y buscar el producto más parecido

    *Nivel: alto · Capítulo 1.4 · sección 11*

    El *broadcasting* permite operar arrays de formas distintas «estirando» el
    pequeño. Con él se estandariza `X` (una operación que verás en casi todos los
    modelos) y se calculan distancias entre observaciones. Es la base de una idea
    muy simple de ML: **para predecir un producto nuevo, mira cuál se le parece
    más**.

    **Se pide:**

    1. Calcula las medias y las desviaciones típicas **por columna** de `X_prod`
       (`axis=0`) y estandarízala con `(X_prod - medias) / desvios`. Muestra la
       `shape` de las medias, de los desvíos y del resultado, y comprueba con
       `np.allclose` que cada columna estandarizada tiene media 0 y desviación 1.
    2. `ventas_canal` guarda las ventas de cinco productos en tres canales (web,
       tienda y app). Calcula la **distribución porcentual por producto** (cada
       fila debe sumar 100) dividiendo cada fila entre su total con
       `keepdims=True`. Comprueba con `np.allclose` que todas las filas suman
       100. Después, **sin** `keepdims` y dentro de un `try … except
       ValueError`, intenta la misma división e imprime el mensaje del error.
    3. Ha llegado un producto nuevo, `nuevo` (visitas, valoración, precio).
       Calcula su **distancia euclídea** a los 12 productos de `X_prod` con
       broadcasting (`sqrt(suma de (X − nuevo)²)` por filas) y muestra el índice y
       la distancia de los **tres más parecidos**.
    4. Repite el apartado 3 **estandarizando también `nuevo`** con las medias y
       desvíos de `X_prod` (no con los suyos propios, que no tiene). Muestra de
       nuevo los tres más parecidos. Compara el más cercano en cada caso
       mostrando su fila de `X_prod`.

    En «Tu respuesta»: explica qué `shape` tienen los dos operandos de
    `(X_prod - medias)` y qué hace NumPy para restarlos; por qué falla el
    apartado 2 sin `keepdims`; y por qué el producto más parecido **cambia** al
    estandarizar y cuál de los dos resultados es más razonable.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    _rng = np.random.default_rng(5)
    _visitas = _rng.integers(50, 500, size=12)
    _valoraciones = np.round(_rng.uniform(1, 5, size=12), 1)
    _precios = np.round(_rng.uniform(15, 350, size=12), 2)
    X_prod = np.column_stack([_visitas, _valoraciones, _precios])   # (12, 3)
    ventas_canal = np.array([
        [120, 300, 80],     # web, tienda, app
        [450, 150, 400],
        [ 60,  90, 30],
        [200, 600, 100],
        [310, 205, 485],
    ])
    nuevo = np.array([175, 4.7, 307.00])   # visitas, valoración, precio

    # 1. Estandarizar por columnas
    # Calculamos media y desviación típica de cada característica (axis=0 -> forma (3,))
    medias_prod = X_prod.mean(axis=0)
    desvios_prod = X_prod.std(axis=0)
    # Por broadcasting, (12, 3) opera contra (3,) restando y dividiendo columna a columna
    X_prod_est = (X_prod - medias_prod) / desvios_prod
    print(f"Shapes -> medias: {medias_prod.shape}, desvios: {desvios_prod.shape}, X_prod_est: {X_prod_est.shape}")
    # Verificamos que cada columna estandarizada queda centrada en 0 y con desviación 1
    assert np.allclose(X_prod_est.mean(axis=0), 0)
    assert np.allclose(X_prod_est.std(axis=0), 1)

    # 2. Porcentajes por fila con keepdims
    # keepdims=True mantiene la forma (5, 1) para poder dividir cada fila de (5, 3) entre su total
    pct_canal = ventas_canal / ventas_canal.sum(axis=1, keepdims=True) * 100
    print("Distribución porcentual por producto:\n", np.round(pct_canal, 1))
    assert np.allclose(pct_canal.sum(axis=1), 100)

    # Sin keepdims, el total tiene forma (5,), que no es compatible con (5, 3) al alinear por la derecha
    try:
        _ = ventas_canal / ventas_canal.sum(axis=1)
    except ValueError as _e:
        print("Error sin keepdims:", _e)

    # 3. Producto más parecido con las unidades originales
    # Distancia euclídea entre cada fila de X_prod y el vector "nuevo" usando broadcasting
    dist_orig = np.sqrt(((X_prod - nuevo) ** 2).sum(axis=1))
    # argsort devuelve los índices ordenados de menor a mayor distancia; nos quedamos con los 3 primeros
    top3_orig = np.argsort(dist_orig)[:3]
    print("\nTop 3 más parecidos (unidades originales):")
    for _idx in top3_orig:
        print(f"  Índice {_idx:2d} | dist = {dist_orig[_idx]:6.2f} | fila = {X_prod[_idx]}")

    # 4. Producto más parecido estandarizando
    # Estandarizamos "nuevo" usando las MISMAS medias y desvíos de X_prod (regla clave en ML)
    nuevo_est = (nuevo - medias_prod) / desvios_prod
    dist_est = np.sqrt(((X_prod_est - nuevo_est) ** 2).sum(axis=1))
    top3_est = np.argsort(dist_est)[:3]
    print("\nTop 3 más parecidos (estandarizado):")
    for _idx in top3_est:
        print(f"  Índice {_idx:2d} | dist = {dist_est[_idx]:6.2f} | fila = {X_prod[_idx]}")

    # Comparación directa entre el ganador sin estandarizar y el ganador estandarizado
    print(f"\nNuevo producto:               {nuevo}")
    print(f"Más cercano sin estandarizar: {X_prod[top3_orig[0]]} (índice {top3_orig[0]})")
    print(f"Más cercano estandarizando:   {X_prod[top3_est[0]]} (índice {top3_est[0]})")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En (X_prod - medias_prod), X_prod es (12, 3) y medias_prod es (3,). NumPy alinea por la derecha y estira virtualmente las medias 12 veces para restar cada columna.
    Sin keepdims falla porque intenta dividir (5, 3) entre (5,) y las últimas dimensiones (3 y 5) no coinciden.

    Al estandarizar cambia el ganador porque sin hacerlo dominan las columnas con números grandes (visitas y precio) e ignoran la valoración. El resultado estandarizado (índice 7) es más razonable porque pesa las tres variables por igual.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · Simular, repartir y predecir con `X @ w`

    *Nivel: integrador · Capítulo 1.4 · secciones 12 a 14*

    Para terminar, un mini-proyecto con todo lo anterior. Simularás ventas de
    TechShop con una semilla fija, separarás las observaciones en dos grupos y
    medirás si un modelo lineal hecho a mano **mejora** una referencia muy simple:
    predecir siempre la media.

    **Se pide:**

    1. Con `np.random.default_rng(semilla)` simula `n_productos` (200) productos: `visitas` (enteros de
       50 a 499), `valoracion` (uniforme de 1 a 5, con un decimal) y `unidades`
       = `0.3 · visitas + 15 · valoracion + ruido`, donde el ruido es normal de
       media 0 y desviación 12; redondea las unidades a enteros. Construye `X`
       `(200, 2)` e `y` `(200,)`, comprueba sus formas con `assert` y muestra
       las tres primeras filas de `X` y los tres primeros valores de `y`.
    2. Comprueba la **reproducibilidad**: crea un segundo generador con la misma
       semilla, repite la simulación de `visitas` y comprueba con
       `np.array_equal` que obtienes exactamente lo mismo.
    3. **Reparte** con `rng.permutation`: 160 observaciones para entrenar y 40 para
       evaluar. Crea `X_ent`, `X_prueba`, `y_ent`, `y_prueba`, muestra sus
       `shape` y comprueba con `np.isin` que ningún índice está en los dos
       grupos.
    4. Predice con `X_prueba @ w + b` usando `w = [0.25, 12.0]` y `b = 0.0`.
       Muestra la `shape` de la predicción, el **error medio absoluto** (MAE) del
       modelo y el MAE de la **referencia** (predecir siempre la media de
       `y_ent`), ambos en el grupo de prueba y con 2 decimales. Indica cuánto
       mejora (en %).
    5. **Ajusta los pesos a mano**: prueba al menos tres combinaciones de `w` y
       `b` más y quédate con la mejor (menor MAE en **entrenamiento**, no en
       prueba). Muestra una tabla sencilla con las combinaciones probadas y,
       para la elegida, su MAE en prueba.
    6. Muestra las `shape` de `X_ent.T`, de `X_ent.T @ X_ent` y de `X_ent * w`.
       ¿Qué diferencia hay entre `X_ent * w` y `X_ent @ w`?
    7. *Ampliación (opcional).* Ajusta los pesos «de verdad» con
       `np.linalg.lstsq`: añade una columna de unos a `X_ent` (para el sesgo) y
       compara el MAE en prueba con el de tu mejor combinación.

    En «Tu respuesta»: ¿por qué se evalúa en el grupo de prueba y no en el de
    entrenamiento? ¿Mejora tu modelo la referencia? Escribe también una frase
    sobre el límite de trabajar con datos simulados.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    semilla = 2026
    n_productos = 200

    # 1. Simulación reproducible
    # Creamos un generador moderno con semilla fija para que los resultados sean repetibles
    _rng10 = np.random.default_rng(semilla)
    visitas_sim = _rng10.integers(50, 500, size=n_productos)            # enteros en [50, 499]
    valoracion_sim = np.round(_rng10.uniform(1, 5, size=n_productos), 1) # decimales en [1, 5]
    ruido_sim = _rng10.normal(0, 12, size=n_productos)                  # ruido gaussiano N(0, 12)
    # Generamos el objetivo con una relación lineal más ruido y redondeamos a enteros
    unidades_sim = np.round(0.3 * visitas_sim + 15 * valoracion_sim + ruido_sim).astype(int)

    # Construimos matriz de características X (200, 2) y vector objetivo y (200,)
    X_sim = np.column_stack([visitas_sim, valoracion_sim])
    y_sim = unidades_sim
    assert X_sim.shape == (200, 2)
    assert y_sim.shape == (200,)
    print("3 primeras filas de X:\n", X_sim[:3])
    print("3 primeros valores de y:", y_sim[:3])

    # 2. Reproducibilidad
    # Al crear un segundo generador con la misma semilla, la secuencia aleatoria debe ser idéntica
    _rng10_rep = np.random.default_rng(semilla)
    visitas_rep = _rng10_rep.integers(50, 500, size=n_productos)
    assert np.array_equal(visitas_sim, visitas_rep)
    print("Reproducibilidad comprobada con éxito.")

    # 3. Reparto entrenamiento / prueba
    # Barajamos los índices del 0 al 199 sin repetición y cortamos en 160 / 40
    indices_perm = _rng10.permutation(n_productos)
    idx_ent, idx_prueba = indices_perm[:160], indices_perm[160:]
    X_ent, X_prueba = X_sim[idx_ent], X_sim[idx_prueba]
    y_ent, y_prueba = y_sim[idx_ent], y_sim[idx_prueba]
    print(f"Shapes -> X_ent: {X_ent.shape}, X_prueba: {X_prueba.shape}, y_ent: {y_ent.shape}, y_prueba: {y_prueba.shape}")
    # Verificamos que no hay fuga de datos (ningún índice está en ambos conjuntos)
    assert not np.isin(idx_ent, idx_prueba).any()

    # 4. Predicción y comparación con la referencia
    w_ini = np.array([0.25, 12.0])
    b_ini = 0.0
    # Producto matricial X @ w + b para obtener una predicción por cada producto de prueba
    pred_ini = X_prueba @ w_ini + b_ini
    # MAE (Mean Absolute Error): media del valor absoluto de los errores
    mae_modelo = np.abs(y_prueba - pred_ini).mean()
    # Referencia (baseline): predecir siempre la media del conjunto de entrenamiento
    mae_ref = np.abs(y_prueba - y_ent.mean()).mean()
    mejora_pct = (mae_ref - mae_modelo) / mae_ref * 100
    print(f"pred_ini.shape: {pred_ini.shape}")
    print(f"MAE modelo inicial: {mae_modelo:.2f} | MAE referencia: {mae_ref:.2f} | Mejora: {mejora_pct:.1f}%")

    # 5. Ajuste a mano (se elige con el entrenamiento)
    combinaciones = [
        (np.array([0.25, 12.0]), 0.0),
        (np.array([0.28, 14.0]), 0.0),
        (np.array([0.30, 15.0]), 0.0),
        (np.array([0.31, 14.5]), -2.0),
    ]
    mejor_mae_ent = np.inf
    mejor_comb = None

    print("\nAjuste manual (evaluado en entrenamiento):")
    print(f"{'w':<16} | {'b':>5} | {'MAE ent.':>8}")
    print("-" * 36)
    for _w, _b in combinaciones:
        # Evaluamos cada candidato ÚNICAMENTE sobre entrenamiento para no hacer trampa con prueba
        _mae_e = np.abs(y_ent - (X_ent @ _w + _b)).mean()
        print(f"{str(_w):<16} | {_b:5.1f} | {_mae_e:8.2f}")
        if _mae_e < mejor_mae_ent:
            mejor_mae_ent = _mae_e
            mejor_comb = (_w, _b)

    # Una vez elegida la mejor combinación, la evaluamos en el conjunto de prueba
    _w_best, _b_best = mejor_comb
    mae_mejor_prueba = np.abs(y_prueba - (X_prueba @ _w_best + _b_best)).mean()
    print(f"Mejor combinación elegida: w={_w_best}, b={_b_best} -> MAE en prueba: {mae_mejor_prueba:.2f}")

    # 6. Formas y diferencia entre * y @
    print("\nX_ent.T.shape:", X_ent.T.shape)               # transpuesta: (2, 160)
    print("(X_ent.T @ X_ent).shape:", (X_ent.T @ X_ent).shape)  # producto matricial: (2, 2)
    print("(X_ent * w_ini).shape:", (X_ent * w_ini).shape)      # multiplicación elemento a elemento: (160, 2)

    # 7. Ampliación (opcional): mínimos cuadrados
    # Añadimos una columna de unos a X para que lstsq estime también el término independiente (sesgo b)
    X_ent_aug = np.column_stack([X_ent, np.ones(X_ent.shape[0])])
    X_prueba_aug = np.column_stack([X_prueba, np.ones(X_prueba.shape[0])])
    # lstsq resuelve el ajuste lineal óptimo por mínimos cuadrados sobre entrenamiento
    params_lstsq, _, _, _ = np.linalg.lstsq(X_ent_aug, y_ent, rcond=None)
    pred_lstsq = X_prueba_aug @ params_lstsq
    mae_lstsq = np.abs(y_prueba - pred_lstsq).mean()
    print(f"\nMínimos cuadrados -> w={np.round(params_lstsq[:2], 4)}, b={params_lstsq[2]:.4f} | MAE prueba: {mae_lstsq:.2f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    X_ent * w multiplica elemento a elemento devolviendo una matriz (160, 2); X_ent @ w hace el producto matricial sumando cada fila para dar el vector de predicciones (160,).
    Se evalúa en prueba para comprobar si generaliza a datos nuevos y evitar el sobreajuste (overfitting).
    Sí mejora la referencia: baja el MAE de 30,24 a 23,47 al inicio y a 10,04 tras ajustar los pesos.
    El límite de los datos simulados es que siguen una fórmula lineal perfecta inventada por nosotros, sin anomalías ni la complejidad de los datos reales.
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
    - [ ] He usado operaciones vectorizadas, sin bucles sobre los elementos.
    - [ ] He comprobado las `shape` de `X` e `y` y he usado la misma máscara en ambas.
    - [ ] No he modificado los datos de partida (he trabajado con `.copy()`).
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
