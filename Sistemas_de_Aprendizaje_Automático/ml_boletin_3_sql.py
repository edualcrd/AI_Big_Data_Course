import marimo

__generated_with = "0.23.16"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Boletín 3 · SQL y bases de datos

    **Machine Learning · Unidad 1 · Capítulo 1.6**

    Este boletín tiene **10 ejercicios** y sigue el orden del capítulo. Trabajarás
    con una pequeña base de datos de una tienda, TechShop, que se crea dentro del
    propio cuaderno: no necesitas descargar ningún archivo.

    | Bloque | Ejercicios | Tema |
    |---|---|---|
    | 1 · Consultar una tabla | 1 a 3 | `SELECT`, `ORDER BY`, `WHERE`, `NULL` |
    | 2 · Calcular y resumir | 4 a 6 | `CASE`, fechas, `GROUP BY`, `HAVING` |
    | 3 · Combinar tablas | 7 y 8 | `JOIN`, subconsultas, `WITH` |
    | 4 · Modificar datos y usar Python | 9 y 10 | `INSERT`, `UPDATE`, `DELETE`, parámetros, Pandas |

    La dificultad **sube poco a poco**.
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
    2. Una celda de **código**. Escribe tu código debajo de cada apartado.
    3. Una celda **«Tu respuesta»**: haz **doble clic** para editarla y escribe tu
       explicación.

    **Cómo lanzar una consulta.** Usa la función `consultar`, que ya está escrita:
    devuelve el resultado como una tabla de Pandas. Muéstralo con `print()`:

    ```python
    print(consultar('''
        SELECT nombre, categoria
        FROM productos
    '''))
    ```

    Escribe la consulta entre **tres comillas**: así puede ocupar varias líneas.
    Dentro de la consulta, los textos van entre comillas simples (`'Madrid'`).

    **Cómo leer las tablas.**

    - La primera columna (0, 1, 2…) solo numera las filas del resultado. No es un
      dato de la base.
    - Un valor ausente (`NULL`) puede verse como `NaN` o como `None`.
    - Una columna de números con algún ausente se muestra con decimales (`34.0`).

    **Reglas.**

    - Usa en las columnas los **nombres que pide el enunciado** (con `AS`).
    - Respeta el **orden** que se pide en cada apartado.
    - Resuelve cada apartado **con SQL**, salvo que el enunciado diga Pandas. No
      escribas los resultados a mano.
    - **Un nombre solo puede crearse en una celda** de marimo. Si necesitas una
      variable que no pide el enunciado, empieza su nombre por `_`.
    - No modifiques la celda de datos.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto: resultado correcto,
    consulta **legible** (una cláusula por línea) y una **justificación** breve en
    «Tu respuesta».

    **Un hábito útil.** Antes de ejecutar, **predice cuántas filas** saldrán.

    **Entrega.** Guarda el archivo y súbelo a la tarea de Moodle. Los apartados
    marcados *Ampliación (opcional)* no son obligatorios.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## La base de datos

    La celda siguiente crea la base de TechShop **en memoria**. **No la
    modifiques.**

    | Tabla | Columnas |
    |---|---|
    | `productos` (7 filas) | `id_producto`, `nombre`, `categoria`, `margen` (fracción del precio que es beneficio) |
    | `pedidos` (16 filas) | `id_pedido`, `fecha`, `ciudad`, `canal`, `id_producto`, `cantidad`, `precio_unitario`, `total`, `edad_cliente` |
    | `resenas` (10 filas) | `id_resena`, `id_producto`, `puntuacion`, `comentario` |

    `id_producto` relaciona las tres tablas. `edad_cliente`, `puntuacion` y
    `comentario` tienen valores **ausentes** (`NULL`).
    """)
    return


@app.cell
def _():
    import sqlite3

    import pandas as pd          # lo usa «consultar»; no necesitas conocerlo

    pd.set_option("display.width", 200)         # tablas anchas en una sola línea
    pd.set_option("display.max_columns", 20)    # que no oculte columnas con «...»

    con = sqlite3.connect(":memory:")
    con.executescript("""
    PRAGMA foreign_keys = ON;

    CREATE TABLE productos (
        id_producto TEXT PRIMARY KEY,
        nombre      TEXT NOT NULL,
        categoria   TEXT NOT NULL,
        margen      REAL NOT NULL
    );

    CREATE TABLE pedidos (
        id_pedido       TEXT PRIMARY KEY,
        fecha           TEXT NOT NULL,
        ciudad          TEXT NOT NULL,
        canal           TEXT NOT NULL,
        id_producto     TEXT NOT NULL REFERENCES productos (id_producto),
        cantidad        INTEGER NOT NULL CHECK (cantidad > 0),
        precio_unitario REAL NOT NULL,
        total           REAL NOT NULL,
        edad_cliente    INTEGER
    );

    CREATE TABLE resenas (
        id_resena   TEXT PRIMARY KEY,
        id_producto TEXT NOT NULL REFERENCES productos (id_producto),
        puntuacion  INTEGER,
        comentario  TEXT
    );

    INSERT INTO productos VALUES
        ('PR-01', 'Teclado',     'Periféricos', 0.20),
        ('PR-02', 'Monitor',     'Pantallas',   0.30),
        ('PR-03', 'Ratón',       'Periféricos', 0.40),
        ('PR-04', 'Webcam',      'Imagen',      0.25),
        ('PR-05', 'Auriculares', 'Audio',       0.35),
        ('PR-06', 'Hub USB',     'Periféricos', 0.45),
        ('PR-07', 'Alfombrilla', 'Periféricos', 0.50);

    INSERT INTO pedidos VALUES
        ('P-001', '2026-01-05', 'Madrid',   'online', 'PR-01', 1,  45,  45, 34),
        ('P-002', '2026-01-12', 'Sevilla',  'tienda', 'PR-02', 1, 180, 180, 52),
        ('P-003', '2026-01-20', 'Madrid',   'online', 'PR-03', 3,  20,  60, NULL),
        ('P-004', '2026-02-02', 'Valencia', 'online', 'PR-04', 2,  60, 120, 28),
        ('P-005', '2026-02-09', 'Madrid',   'tienda', 'PR-05', 1,  75,  75, 41),
        ('P-006', '2026-02-17', 'Sevilla',  'online', 'PR-01', 2,  45,  90, NULL),
        ('P-007', '2026-02-25', 'Madrid',   'online', 'PR-02', 2, 180, 360, 37),
        ('P-008', '2026-03-03', 'Valencia', 'tienda', 'PR-06', 4,  15,  60, 23),
        ('P-009', '2026-03-11', 'Sevilla',  'tienda', 'PR-03', 2,  20,  40, 45),
        ('P-010', '2026-03-18', 'Valencia', 'online', 'PR-05', 1,  75,  75, 31),
        ('P-011', '2026-03-26', 'Valencia', 'tienda', 'PR-02', 1, 170, 170, NULL),
        ('P-012', '2026-04-04', 'Madrid',   'online', 'PR-04', 1,  60,  60, 29),
        ('P-013', '2026-04-14', 'Madrid',   'tienda', 'PR-01', 3,  45, 135, 48),
        ('P-014', '2026-04-22', 'Sevilla',  'online', 'PR-06', 2,  15,  30, 26),
        ('P-015', '2026-04-30', 'Sevilla',  'online', 'PR-05', 2,  75, 150, 39),
        ('P-016', '2026-05-06', 'Valencia', 'online', 'PR-03', 5,  20, 100, 33);

    INSERT INTO resenas VALUES
        ('R-01', 'PR-01', 5,    'Muy cómodo'),
        ('R-02', 'PR-01', 4,    NULL),
        ('R-03', 'PR-02', 4,    'Buena imagen'),
        ('R-04', 'PR-02', 5,    'Perfecto'),
        ('R-05', 'PR-02', 3,    NULL),
        ('R-06', 'PR-03', 3,    'Algo pequeño'),
        ('R-07', 'PR-03', NULL, 'Llegó tarde'),
        ('R-08', 'PR-04', NULL, NULL),
        ('R-09', 'PR-05', 4,    'Suena bien'),
        ('R-10', 'PR-05', 2,    'Se rompió');
    """)


    def consultar(sql, parametros=(), conexion=con):
        """Ejecuta una consulta SELECT y devuelve el resultado como una tabla."""
        return pd.read_sql_query(sql, conexion, params=parametros)

    return con, consultar, sqlite3


# ─────────────────────────────────────────────────────────────────────────────
# BLOQUE 1 · CONSULTAR UNA TABLA
# ─────────────────────────────────────────────────────────────────────────────


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Consultar una tabla

    ## Ejercicio 1 · Elegir, ordenar y limitar

    *Nivel: básico · Capítulo 1.6 · secciones 3.1 y 3.2*

    **Se pide:**

    1. Muestra **todas** las columnas de `productos`.
    2. Muestra `id_pedido`, `ciudad` y `total` de los **5 primeros** pedidos,
       ordenados por `id_pedido`.
    3. Muestra `id_pedido` y `total` de los **3 pedidos de mayor importe**, de
       mayor a menor.
    4. Muestra `ciudad`, `id_pedido` y `total` de todos los pedidos, ordenados por
       `ciudad` (de la A a la Z), dentro de cada ciudad por `total` de mayor a
       menor y, si hay empate, por `id_pedido`.

    En «Tu respuesta»: ¿por qué un `LIMIT` sin `ORDER BY` no sirve para saber
    cuáles son los pedidos mayores?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM pedidos LIMIT 3"))  # para ver cómo son los datos

    # 1. Todos los productos
    print(consultar("SELECT * FROM productos"))

    # 2. Los 5 primeros pedidos
    print(consultar("""
        SELECT id_pedido, ciudad, total
        FROM pedidos
        ORDER BY id_pedido
        LIMIT 5
    """))

    # 3. Los 3 de mayor importe
    print(consultar("""
        SELECT id_pedido, total
        FROM pedidos
        ORDER BY total DESC
        LIMIT 3
    """))

    # 4. Ordenar por varias columnas
    print(consultar("""
        SELECT ciudad, id_pedido, total
        FROM pedidos
        ORDER BY ciudad, total DESC, id_pedido
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    LIMIT sin ORDER BY no garantiza qué filas serán las mayores: la base puede devolver las filas en otro orden y LIMIT se limita a las primeras que encuentre. Hace falta ORDER BY total DESC y después LIMIT.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · Filtrar con `WHERE`

    *Nivel: básico · Capítulo 1.6 · secciones 3.2 y 3.3*

    **Se pide** (ordena por `id_pedido` las tablas de pedidos):

    1. `id_pedido` y `total` de los pedidos **online** de **Madrid**.
    2. `id_pedido`, `ciudad` y `total` de los pedidos de **Sevilla o Valencia**
       con un total **entre 60 y 150** (ambos incluidos). Usa `IN` y `BETWEEN`.
    3. `nombre` de los productos que **empiezan por A** (con `LIKE`), ordenados por
       nombre.
    4. Las **ciudades distintas** que hay en `pedidos`, de la A a la Z.
    5. Cuenta, con `COUNT(*) AS pedidos`, los pedidos **de tienda** que son de
       **Madrid o de Sevilla**. Escribe las condiciones **en este orden**: ciudad
       Madrid, `OR` ciudad Sevilla, `AND` canal tienda. Hazlo **con paréntesis**
       alrededor de las dos ciudades y después **sin ellos**, y compara.

    En «Tu respuesta»: ¿por qué cambian los dos resultados del apartado 5?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM pedidos LIMIT 3"))  # para ver cómo son los datos

    # 1. Online de Madrid
    print(consultar("""
        SELECT id_pedido, total
        FROM pedidos
        WHERE canal = 'online' AND ciudad = 'Madrid'
        ORDER BY id_pedido
    """))

    # 2. IN y BETWEEN
    print(consultar("""
        SELECT id_pedido, ciudad, total
        FROM pedidos
        WHERE ciudad IN ('Sevilla', 'Valencia')
          AND total BETWEEN 60 AND 150
        ORDER BY id_pedido
    """))

    # 3. LIKE
    print(consultar("""
        SELECT nombre
        FROM productos
        WHERE nombre LIKE 'A%'
        ORDER BY nombre
    """))

    # 4. DISTINCT
    print(consultar("""
        SELECT DISTINCT ciudad
        FROM pedidos
        ORDER BY ciudad
    """))

    # 5. Con paréntesis y sin ellos
    print(consultar("""
        SELECT COUNT(*) AS pedidos
        FROM pedidos
        WHERE (ciudad = 'Madrid' OR ciudad = 'Sevilla')
          AND canal = 'tienda'
    """))
    print(consultar("""
        SELECT COUNT(*) AS pedidos
        FROM pedidos
        WHERE ciudad = 'Madrid' OR ciudad = 'Sevilla'
          AND canal = 'tienda'
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Los paréntesis hacen que se aplique canal = 'tienda' a Madrid y Sevilla. Sin paréntesis prevalece AND sobre OR: la condición equivale a ciudad = 'Madrid' OR (ciudad = 'Sevilla' AND canal = 'tienda'), así que también cuenta pedidos online de Madrid.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · Valores ausentes (`NULL`)

    *Nivel: básico · Capítulo 1.6 · sección 4*

    **Se pide:**

    1. En una sola consulta: número de pedidos (`filas`), número de pedidos con
       edad (`con_edad`) y edad media con 2 decimales (`edad_media`).
    2. Cuenta los pedidos sin edad escribiendo `edad_cliente = NULL` y después
       `edad_cliente IS NULL`. Llama `pedidos` al recuento.
    3. Muestra `id_resena`, `puntuacion` y `comentario` de las reseñas a las que
       les falta la puntuación **o** el comentario, ordenadas por `id_resena`. En
       lugar de un comentario ausente debe verse `'sin comentario'`.
    4. Calcula sobre `resenas`, en una sola consulta: `AVG(puntuacion)` como
       `media_avg` y `SUM(puntuacion) * 1.0 / COUNT(*)` como `media_filas`.

    En «Tu respuesta»: explica el resultado del apartado 2 y di cuál de las dos
    medias del apartado 4 es la correcta y por qué.
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM resenas LIMIT 3"))  # para ver cómo son los datos

    # 1. Filas, valores y media
    print(consultar("""
        SELECT COUNT(*) AS filas,
               COUNT(edad_cliente) AS con_edad,
               ROUND(AVG(edad_cliente), 2) AS edad_media
        FROM pedidos
    """))

    # 2. = NULL frente a IS NULL
    print(consultar("""
        SELECT COUNT(*) AS pedidos
        FROM pedidos
        WHERE edad_cliente = NULL
    """))
    print(consultar("""
        SELECT COUNT(*) AS pedidos
        FROM pedidos
        WHERE edad_cliente IS NULL
    """))

    # 3. Reseñas incompletas
    print(consultar("""
        SELECT id_resena,
               puntuacion,
               COALESCE(comentario, 'sin comentario') AS comentario
        FROM resenas
        WHERE puntuacion IS NULL OR comentario IS NULL
        ORDER BY id_resena
    """))

    # 4. Dos medias
    print(consultar("""
        SELECT AVG(puntuacion) AS media_avg,
               SUM(puntuacion) * 1.0 / COUNT(*) AS media_filas
        FROM resenas
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En el apartado 2, edad_cliente = NULL no encuentra ninguna fila porque el comparador = no puede usar valores NULL. Hay que usar IS NULL. La media correcta es media_avg, porque AVG ignora los NULL; dividir SUM(puntuacion) entre COUNT(*) incluye las 10 filas y trata los dos NULL como cero.
    """)
    return


# ─────────────────────────────────────────────────────────────────────────────
# BLOQUE 2 · CALCULAR Y RESUMIR
# ─────────────────────────────────────────────────────────────────────────────


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Calcular y resumir

    ## Ejercicio 4 · Columnas calculadas, `CASE` y fechas

    *Nivel: básico · Capítulo 1.6 · sección 5*

    **Se pide:**

    1. `id_pedido`, `total` y el total con un 21 % de IVA, con 2 decimales
       (`total_iva`), de los **3 pedidos de mayor importe**, de mayor a menor.
    2. `id_pedido`, `total` y una columna `tramo`, ordenado por `id_pedido`:
       `'pequeño'` si el total es **menor que 60**; `'mediano'` si es **60 o más y
       menor que 150**; `'grande'` si es **150 o más**.
    3. `id_pedido`, `fecha` y `mes` (con `strftime`) de los pedidos de **marzo**,
       ordenados por `id_pedido`.

    En «Tu respuesta»: ¿en qué tramo cae un pedido de 60 €? ¿Y uno de 150 €? ¿Por
    qué en el `CASE` importa el orden de las condiciones?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM pedidos LIMIT 3"))  # para ver cómo son los datos

    # 1. Total con IVA
    print(consultar("""
        SELECT id_pedido,
               total,
               ROUND(total * 1.21, 2) AS total_iva
        FROM pedidos
        ORDER BY total DESC
        LIMIT 3
    """))

    # 2. Tramos con CASE
    print(consultar("""
        SELECT id_pedido,
               total,
               CASE
                   WHEN total < 60 THEN 'pequeño'
                   WHEN total < 150 THEN 'mediano'
                   ELSE 'grande'
               END AS tramo
        FROM pedidos
        ORDER BY id_pedido
    """))

    # 3. Pedidos de marzo
    print(consultar("""
        SELECT id_pedido,
               fecha,
               strftime('%m', fecha) AS mes
        FROM pedidos
        WHERE strftime('%m', fecha) = '03'
        ORDER BY id_pedido
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Un pedido de 60 € cae en mediano y uno de 150 € cae en grande. CASE se evalúa por orden y termina en la primera condición verdadera, por eso pequeño debe estar antes de mediano y mediano antes de grande.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Agregar y agrupar

    *Nivel: medio · Capítulo 1.6 · sección 6*

    **Se pide:**

    1. De todos los pedidos: `pedidos` (cuántos), `ingresos` (suma de `total`),
       `ticket_medio` (media, con 2 decimales) y `maximo`.
    2. Por **ciudad**: `ciudad`, `pedidos` e `ingresos`, de más a menos ingresos.
    3. Por **producto**: `id_producto`, `unidades` (suma de `cantidad`) e
       `ingresos`, de más a menos ingresos.
    4. Por **ciudad y canal**: `ciudad`, `canal`, `pedidos` e `ingresos`, ordenado
       por ciudad y canal.
    5. Por **mes**: `mes`, `pedidos` e `ingresos`, ordenado por mes.

    En «Tu respuesta»: ¿qué ciudad ingresa más? ¿Por qué no sería correcto añadir
    `canal` al `SELECT` del apartado 2 sin añadirlo al `GROUP BY`?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM pedidos LIMIT 3"))  # para ver cómo son los datos

    # 1. Resumen general
    print(consultar("""
        SELECT COUNT(*) AS pedidos,
               SUM(total) AS ingresos,
               ROUND(AVG(total), 2) AS ticket_medio,
               MAX(total) AS maximo
        FROM pedidos
    """))

    # 2. Por ciudad
    print(consultar("""
        SELECT ciudad,
               COUNT(*) AS pedidos,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY ciudad
        ORDER BY ingresos DESC
    """))

    # 3. Por producto
    print(consultar("""
        SELECT id_producto,
               SUM(cantidad) AS unidades,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY id_producto
        ORDER BY ingresos DESC
    """))

    # 4. Por ciudad y canal
    print(consultar("""
        SELECT ciudad,
               canal,
               COUNT(*) AS pedidos,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY ciudad, canal
        ORDER BY ciudad, canal
    """))

    # 5. Por mes
    print(consultar("""
        SELECT strftime('%m', fecha) AS mes,
               COUNT(*) AS pedidos,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY mes
        ORDER BY mes
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Madrid ingresa más. El canal no se puede mostrar al agrupar solo por ciudad sin incluirlo en GROUP BY, porque una fila de grupo de ciudad tendría varios canales y SQL no podría decidir qué canal único mostrar.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 6 · Filtrar grupos con `HAVING`

    *Nivel: medio · Capítulo 1.6 · sección 6.1*

    **Se pide:**

    1. `ciudad` e `ingresos` de las ciudades que ingresan **más de 500 €**, de más
       a menos.
    2. `id_producto` y `pedidos` de los productos con **3 pedidos o más**,
       ordenado por `id_producto`.
    3. Contando **solo los pedidos online**: `ciudad` e `ingresos` de las ciudades
       que ingresan **más de 280 €** por ese canal, de más a menos.

    En «Tu respuesta»: en el apartado 3, ¿qué condición va en `WHERE` y cuál en
    `HAVING`? ¿Por qué no se puede escribir `WHERE SUM(total) > 280`?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM pedidos LIMIT 3"))  # para ver cómo son los datos

    # 1. Ciudades con más de 500 €
    print(consultar("""
        SELECT ciudad,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY ciudad
        HAVING SUM(total) > 500
        ORDER BY ingresos DESC
    """))

    # 2. Productos con 3 pedidos o más
    print(consultar("""
        SELECT id_producto,
               COUNT(*) AS pedidos
        FROM pedidos
        GROUP BY id_producto
        HAVING COUNT(*) >= 3
        ORDER BY id_producto
    """))

    # 3. Ventas online por ciudad
    print(consultar("""
        SELECT ciudad,
               SUM(total) AS ingresos
        FROM pedidos
        WHERE canal = 'online'
        GROUP BY ciudad
        HAVING SUM(total) > 280
        ORDER BY ingresos DESC
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    WHERE canal = 'online' filtra las filas antes de agrupar y HAVING SUM(total) > 280 filtra los grupos ya agregados. WHERE no puede usar SUM(total) porque SUM se calcula después de formar los grupos.
    """)
    return


# ─────────────────────────────────────────────────────────────────────────────
# BLOQUE 3 · COMBINAR TABLAS
# ─────────────────────────────────────────────────────────────────────────────


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Combinar tablas

    ## Ejercicio 7 · `JOIN` y `LEFT JOIN`

    *Nivel: medio · Capítulo 1.6 · secciones 7.1 y 7.3*

    **Se pide:**

    1. Une `pedidos` con `productos` y muestra `id_pedido`, `nombre`, `categoria`
       y `total` de los **5 primeros** pedidos (por `id_pedido`).
    2. Cuenta las filas de esa unión completa (`filas`) y compáralas con las de
       `pedidos`.
    3. **Beneficio** de cada producto **que tiene ventas** (usa `JOIN`): `nombre` y
       `beneficio` (suma de `total * margen`, con 2 decimales), de más a menos.
    4. Con un `LEFT JOIN` desde `productos`: `nombre`, `pedidos` (cuántos) e
       `ingresos` (0 si no tiene ventas) de **los 7 productos**, ordenado por
       `pedidos` de más a menos y, si hay empate, por `nombre`.
    5. `nombre` de los productos **sin ninguna reseña**, ordenado por `nombre`.

    En «Tu respuesta»: en el apartado 4, ¿qué diferencia habría entre `COUNT(*)`
    y `COUNT(p.id_pedido)` para la alfombrilla? ¿Qué pasaría con ella con un
    `JOIN` normal?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM productos LIMIT 3"))  # para ver cómo son los datos

    # 1. Unir pedidos y productos
    print(consultar("""
        SELECT p.id_pedido,
               pr.nombre,
               pr.categoria,
               p.total
        FROM pedidos AS p
        JOIN productos AS pr ON p.id_producto = pr.id_producto
        ORDER BY p.id_pedido
        LIMIT 5
    """))

    # 2. Comprobar el número de filas
    print(consultar("""
        SELECT COUNT(*) AS filas
        FROM pedidos AS p
        JOIN productos AS pr ON p.id_producto = pr.id_producto
    """))

    # 3. Beneficio por producto
    print(consultar("""
        SELECT pr.nombre,
               ROUND(SUM(p.total * pr.margen), 2) AS beneficio
        FROM pedidos AS p
        JOIN productos AS pr ON p.id_producto = pr.id_producto
        GROUP BY pr.nombre
        ORDER BY beneficio DESC
    """))

    # 4. Todos los productos, hayan vendido o no
    print(consultar("""
        SELECT pr.nombre,
               COUNT(p.id_pedido) AS pedidos,
               COALESCE(SUM(p.total), 0) AS ingresos
        FROM productos AS pr
        LEFT JOIN pedidos AS p ON pr.id_producto = p.id_producto
        GROUP BY pr.nombre
        ORDER BY pedidos DESC, pr.nombre
    """))

    # 5. Productos sin reseñas
    print(consultar("""
        SELECT pr.nombre
        FROM productos AS pr
        LEFT JOIN resenas AS r ON pr.id_producto = r.id_producto
        WHERE r.id_resena IS NULL
        ORDER BY pr.nombre
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En un LEFT JOIN, COUNT(*) cuenta la fila ficticia que SQL crea para la alfombrilla y daría 1, mientras COUNT(p.id_pedido) cuenta solo pedidos reales y da 0. Con un JOIN normal, la alfombrilla desaparece porque no tiene coincidencias en pedidos.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 8 · Subconsultas y `WITH`

    *Nivel: medio · Capítulo 1.6 · secciones 8.1 y 8.2*

    **Se pide:**

    1. `id_pedido` y `total` de los pedidos cuyo total **supera la media**, de
       mayor a menor. La media se calcula con una subconsulta.
    2. Une directamente `pedidos` con `resenas` por `id_producto` y muestra
       `filas` (cuántas) y `total_sumado` (suma de `total`).
    3. Calcula bien el resumen por producto con **dos consultas `WITH`**: una que
       resuma los pedidos (`pedidos`, `ingresos`) y otra las reseñas (`n_resenas`,
       `puntuacion_media` con 2 decimales). Únelas con `productos` y muestra
       `nombre` y esas cuatro columnas, solo para los productos **que tienen
       pedidos y reseñas**, de más a menos ingresos.
    4. *Ampliación (opcional).* Con `ROW_NUMBER`, muestra el pedido de mayor total
       de **cada ciudad** (`ciudad`, `id_pedido`, `total`).

    En «Tu respuesta»: ¿por qué el apartado 2 da un total mucho mayor que los
    ingresos reales? ¿Por qué aparece vacía una puntuación media?
    """)
    return


@app.cell
def _(consultar):
    print(consultar("SELECT * FROM resenas LIMIT 3"))  # para ver cómo son los datos

    # 1. Pedidos por encima de la media
    print(consultar("""
        SELECT id_pedido, total
        FROM pedidos
        WHERE total > (SELECT AVG(total) FROM pedidos)
        ORDER BY total DESC
    """))

    # 2. Unión directa (la trampa)
    print(consultar("""
        SELECT COUNT(*) AS filas,
               SUM(p.total) AS total_sumado
        FROM pedidos AS p
        JOIN resenas AS r ON p.id_producto = r.id_producto
    """))

    # 3. Resumir primero y unir después
    print(consultar("""
        WITH resumen_pedidos AS (
            SELECT id_producto,
                   COUNT(*) AS pedidos,
                   SUM(total) AS ingresos
            FROM pedidos
            GROUP BY id_producto
        ),
        resumen_resenas AS (
            SELECT id_producto,
                   COUNT(*) AS n_resenas,
                   ROUND(AVG(puntuacion), 2) AS puntuacion_media
            FROM resenas
            GROUP BY id_producto
        )
        SELECT pr.nombre,
               rp.pedidos,
               rp.ingresos,
               rr.n_resenas,
               rr.puntuacion_media
        FROM productos AS pr
        JOIN resumen_pedidos AS rp ON pr.id_producto = rp.id_producto
        JOIN resumen_resenas AS rr ON pr.id_producto = rr.id_producto
        ORDER BY rp.ingresos DESC
    """))

    # 4. Ampliación (opcional): el mayor pedido de cada ciudad
    print(consultar("""
        WITH ranking AS (
            SELECT ciudad,
                   id_pedido,
                   total,
                   ROW_NUMBER() OVER (
                       PARTITION BY ciudad
                       ORDER BY total DESC, id_pedido
                   ) AS puesto
            FROM pedidos
        )
        SELECT ciudad, id_pedido, total
        FROM ranking
        WHERE puesto = 1
        ORDER BY ciudad
    """))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    El apartado 2 une cada pedido con todas las reseñas de su producto, multiplicando filas y sumando varias veces el total de cada pedido. Por eso el total es mucho mayor. Aparece vacía una puntuación media cuando un producto solo tiene puntuaciones NULL, porque AVG las ignora y no quedan valores para calcular.
    """)
    return


# ─────────────────────────────────────────────────────────────────────────────
# BLOQUE 4 · MODIFICAR DATOS Y USAR PYTHON
# ─────────────────────────────────────────────────────────────────────────────


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Modificar datos y usar Python

    ## Ejercicio 9 · Modificar y deshacer

    *Nivel: medio · Capítulo 1.6 · secciones 9 y 10.3*

    La celda crea `con_ej9`, una **copia** de la base. Haz aquí todos los cambios,
    así no estropeas la original. Para modificar usa `con_ej9.execute(...)` y para
    consultar, `consultar("...", conexion=con_ej9)`.

    **Se pide**, en este orden:

    1. Inserta el pedido `P-017`: fecha `2026-05-12`, Madrid, tienda, producto
       `PR-07`, 2 unidades a 12 €, total 24, **sin edad**. Muestra esa fila.
    2. Cambia el canal del pedido `P-005` a `online` y muestra cuántas filas se han
       modificado (`rowcount`).
    3. Confirma los dos cambios con `commit()`.
    4. Borra los pedidos con total **menor que 50**. Muestra cuántas filas se han
       borrado y cuántas quedan.
    5. Deshaz el borrado con `rollback()` y muestra cuántas filas hay ahora.
    6. Intenta insertar un pedido con `cantidad` 0 y otro del producto `PR-99`,
       cada uno dentro de un `try … except sqlite3.IntegrityError`. Muestra los
       mensajes de error.

    En «Tu respuesta»: ¿por qué el `rollback()` no ha borrado el pedido `P-017`?
    ¿Qué ocurre con un `DELETE` sin `WHERE`?
    """)
    return


@app.cell
def _(con, consultar, sqlite3):
    # Copia de la base para este ejercicio (no modifiques estas líneas)
    con_ej9 = sqlite3.connect(":memory:")
    con.backup(con_ej9)
    con_ej9.execute("PRAGMA foreign_keys = ON")
    print(consultar("SELECT COUNT(*) AS filas FROM pedidos", conexion=con_ej9))

    # 1. Insertar
    con_ej9.execute("""
        INSERT INTO pedidos
        VALUES ('P-017', '2026-05-12', 'Madrid', 'tienda', 'PR-07', 2, 12, 24, NULL)
    """)
    print(consultar(
        "SELECT * FROM pedidos WHERE id_pedido = 'P-017'",
        conexion=con_ej9,
    ))

    # 2. Modificar
    _modificados = con_ej9.execute(
        "UPDATE pedidos SET canal = 'online' WHERE id_pedido = 'P-005'"
    ).rowcount
    print("Filas modificadas:", _modificados)

    # 3. Confirmar
    con_ej9.commit()

    # 4. Borrar
    _borrados = con_ej9.execute("DELETE FROM pedidos WHERE total < 50").rowcount
    print("Filas borradas:", _borrados)
    print(consultar(
        "SELECT COUNT(*) AS quedan FROM pedidos",
        conexion=con_ej9,
    ))

    # 5. Deshacer
    con_ej9.rollback()
    print(consultar(
        "SELECT COUNT(*) AS filas FROM pedidos",
        conexion=con_ej9,
    ))

    # 6. Restricciones
    try:
        con_ej9.execute("""
            INSERT INTO pedidos
            VALUES ('P-018', '2026-05-13', 'Madrid', 'online', 'PR-01', 0, 45, 0, NULL)
        """)
    except sqlite3.IntegrityError as error:
        print("Error cantidad cero:", error)

    try:
        con_ej9.execute("""
            INSERT INTO pedidos
            VALUES ('P-019', '2026-05-14', 'Madrid', 'online', 'PR-99', 1, 45, 45, NULL)
        """)
    except sqlite3.IntegrityError as error:
        print("Error producto inexistente:", error)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Rollback deshace solo las operaciones desde el último commit; P-017 se había insertado antes de commit(), así que el commit lo hizo permanente. Un DELETE sin WHERE elimina todas las filas de la tabla.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · SQL desde Python y Pandas

    *Nivel: integrador · Capítulo 1.6 · secciones 10.1, 10.2, 11 y 13.1*

    Cuando un valor lo escribe otra persona (una ciudad en un formulario, por
    ejemplo), **no se pega** dentro del SQL: se pasa aparte, como **parámetro**.

    **Se pide:**

    1. Escribe una función `pedidos_de(ciudad)` que devuelva `id_pedido` y `total`
       de los pedidos de esa ciudad, ordenados por `id_pedido`. Pasa la ciudad como
       parámetro: escribe `?` en la consulta y da `(ciudad,)` como segundo
       argumento de `consultar`. Pruébala con `'Sevilla'`.
    2. La celda trae una consulta **mal hecha** que pega el texto del usuario dentro
       del SQL. Ejecútala y después llama a `pedidos_de(texto_malicioso)`. Compara
       cuántas filas devuelve cada una (usa `len()`).
    3. Ejecuta con `con.execute(...)` una consulta que devuelva `id_pedido` y
       `total` de todos los pedidos, de mayor a menor total. Muestra el primero con
       `fetchone()`, los dos siguientes con `fetchmany(2)` y **cuántos quedan** con
       `fetchall()`.
    4. Con SQL, obtén `mes` e `ingresos` (suma de `total`) por mes, ordenado por
       mes, en un DataFrame `por_mes`. Con **Pandas**, añade la columna
       `variacion_pct`: el cambio respecto al mes anterior, en % y con 1 decimal
       (usa `pct_change()`).
    5. Calcula los ingresos por ciudad de dos formas: con `GROUP BY` en SQL y con
       `groupby` de **Pandas** sobre el resultado de `SELECT * FROM pedidos`.
       Comprueba con `assert` que las cifras coinciden.

    En «Tu respuesta»: ¿por qué la consulta mal hecha devuelve todos los pedidos?
    ¿Por qué `fetchmany(2)` no repite el primer pedido? ¿Por qué `variacion_pct`
    está vacía en el primer mes?
    """)
    return


@app.cell
def _(con, consultar):
    # Datos del ejercicio (no los modifiques)
    texto_malicioso = "Madrid' OR '1'='1"

    # MAL: el texto se convierte en parte de la consulta
    consulta_insegura = f"SELECT id_pedido, total FROM pedidos WHERE ciudad = '{texto_malicioso}'"
    print(consulta_insegura)
    print("Filas con la consulta insegura:", len(consultar(consulta_insegura)))

    # 1. La función con parámetro
    def pedidos_de(ciudad):
        return consultar(
            """
            SELECT id_pedido, total
            FROM pedidos
            WHERE ciudad = ?
            ORDER BY id_pedido
            """,
            (ciudad,),
        )

    print(pedidos_de("Sevilla"))

    # 2. El mismo texto con parámetro
    _pedidos_parametro = pedidos_de(texto_malicioso)
    print("Filas con el parámetro:", len(_pedidos_parametro))
    print(_pedidos_parametro)

    # 3. Leer los resultados poco a poco
    _cursor = con.execute("""
        SELECT id_pedido, total
        FROM pedidos
        ORDER BY total DESC
    """)
    print("Primero:", _cursor.fetchone())
    print("Dos siguientes:", _cursor.fetchmany(2))
    _restantes = _cursor.fetchall()
    print("Cuántos quedan:", len(_restantes))
    print("Restantes:", _restantes)

    # 4. SQL y después Pandas
    por_mes = consultar("""
        SELECT strftime('%m', fecha) AS mes,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY mes
        ORDER BY mes
    """)
    por_mes["variacion_pct"] = (por_mes["ingresos"].pct_change() * 100).round(1)
    print(por_mes)

    # 5. Las mismas cifras con SQL y con Pandas
    por_ciudad_sql = consultar("""
        SELECT ciudad,
               SUM(total) AS ingresos
        FROM pedidos
        GROUP BY ciudad
    """)

    _todos_pedidos = consultar("SELECT * FROM pedidos")
    por_ciudad_pandas = (
        _todos_pedidos.groupby("ciudad")["total"]
        .sum()
        .reset_index()
        .rename(columns={"total": "ingresos"})
    )

    _dict_sql = dict(zip(por_ciudad_sql["ciudad"], por_ciudad_sql["ingresos"]))
    _dict_pandas = dict(zip(por_ciudad_pandas["ciudad"], por_ciudad_pandas["ingresos"]))
    assert _dict_sql == _dict_pandas
    print(por_ciudad_sql)
    print(por_ciudad_pandas)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    La consulta insegura termina formando ciudad = 'Madrid' OR '1'='1': la segunda parte siempre es verdadera, por eso devuelve todos los pedidos. fetchmany(2) toma los dos registros siguientes después de fetchone(), sin volver al principio, así que no repite el primero. variacion_pct está vacía en el primer mes porque pct_change necesita un mes anterior para calcular el cambio.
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
    - [ ] Mis columnas tienen los nombres que pide el enunciado.
    - [ ] He ordenado los resultados como se pide.
    - [ ] He comprobado el número de filas de cada `JOIN`.
    """)
    return


if __name__ == "__main__":
    app.run()
