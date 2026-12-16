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
    # Boletín 3 · Archivos, errores, módulos y objetos

    **Programación de IA · Unidad 1 · Capítulos 1.10 a 1.13**
    (archivos, excepciones y logging, módulos y paquetes, programación orientada
    a objetos)

    Este boletín tiene **10 ejercicios**. Los tres primeros trabajan con archivos;
    del cuarto al sexto, errores y registro de eventos; el séptimo, módulos y
    paquetes; y del octavo al décimo, clases y objetos. El último ejercicio
    combina archivos, errores y objetos.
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
    3. En algunos ejercicios, una celda **«Tu respuesta»**: es texto en Markdown.
       Haz **doble clic** sobre ella para editarla y escribe tu explicación.

    **Reglas de marimo que debes conocer.**

    - En marimo **un nombre solo puede crearse en una celda**: eso incluye
      variables, variables de un `for`, funciones y clases. Si dos celdas crean el
      mismo nombre, marimo marca un error. La solución es usar nombres distintos en
      cada ejercicio o empezar el nombre por `_` (`_total`), que lo deja como
      privado de esa celda.
    - **No modifiques** las variables de datos que aparecen al principio de cada
      celda, salvo que el enunciado lo pida.
    - Muestra los resultados con `print()`. Aparecen en la salida de la celda.
    - No uses `input()`: los datos que "escribiría una persona" ya están en
      variables.
    - La **primera celda** (`import marimo as mo`) es necesaria para que
      funcionen las celdas de texto: no la borres ni la modifiques. En VS Code
      se ve aunque esté marcada como oculta.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Particularidades de este boletín.**

    - Los ejercicios que escriben archivos trabajan en una **carpeta temporal**
      (`carpeta`, que crea la celda de importaciones). Se borra sola al cerrar el
      cuaderno: no ensucia tu disco ni la carpeta del curso.
    - Todas las **importaciones** están en la celda siguiente. En marimo un
      `import` también es una definición y no puede repetirse en otra celda: si
      necesitas otro módulo, añádelo a esa celda.
    - Las celdas deben poder ejecutarse **varias veces** con el mismo resultado:
      empieza siempre escribiendo con `"w"` y no dependas de lo que haya dejado
      una ejecución anterior.
    - Los nombres que crea un `with open(...) as archivo` también son únicos: usa
      un nombre distinto en cada ejercicio (`archivo_ventas`, `archivo_json`…).

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto. Se valora que el
    resultado sea correcto, que el código esté **comentado y sea legible** (nombres
    descriptivos) y que **justifiques** las decisiones cuando el enunciado lo pide.
    Un resultado correcto sin explicación no obtiene la puntuación completa.

    **Entrega.** Guarda el archivo y entrégalo en la tarea correspondiente de Moodle.

    **Ampliaciones.** Los apartados marcados como *Ampliación (opcional)* no son
    necesarios para entregar el boletín.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Importaciones y carpeta de trabajo

    No modifiques esta celda salvo para **añadir** importaciones.
    """)
    return


@app.cell
def _():
    import json
    import logging
    import shutil
    import subprocess
    import sys
    import tempfile
    import textwrap
    from dataclasses import dataclass
    from enum import Enum
    from pathlib import Path

    # Carpeta de trabajo temporal: se borra al cerrar el cuaderno
    carpeta_temporal = tempfile.TemporaryDirectory()
    carpeta = Path(carpeta_temporal.name)
    print("Carpeta de trabajo lista")
    return carpeta, dataclass, Enum, json, logging, shutil, subprocess, sys, textwrap


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Archivos

    ## Ejercicio 1 · El registro de ventas

    *Nivel: básico · Capítulo 1.10*

    TechShop guarda cada venta en una línea de un archivo de texto con el formato
    `CÓDIGO;IMPORTE`.

    **Se pide**, con `with open(...)` y codificación `utf-8` siempre:

    1. Escribe en `carpeta / "ventas.txt"` las cuatro líneas de
       `lineas_iniciales`, **una por línea** (modo `"w"`).
    2. **Añade** al final las dos líneas de `lineas_nuevas` (modo `"a"`).
    3. Recorre el archivo **línea a línea** (sin `read()` completo) y, en **una sola
       pasada**, calcula: número de ventas, total y la venta más alta con su código.
    4. Demuestra con un segundo archivo, `prueba_modo.txt`, la diferencia entre
       `"w"` y `"a"`: escribe tres líneas con `"w"`, vuelve a abrir con `"w"` y
       escribe una, y por último abre con `"a"` y añade otra. Muestra el contenido
       tras cada paso.

    En «Tu respuesta»: ¿qué ocurre con el contenido de un archivo existente si lo
    abres con `"w"`? ¿Qué aporta `with` frente a abrir y cerrar a mano? ¿Por qué se
    indica `encoding="utf-8"`?
    """)
    return


@app.cell
def _(carpeta):
    # Datos del ejercicio (no los modifiques)
    lineas_iniciales = ["TS-0041;43.96", "TS-0042;186.45", "TS-0043;59.90", "TS-0044;312.00"]
    lineas_nuevas = ["TS-0045;27.50", "TS-0046;94.38"]
    ruta_ventas = carpeta / "ventas.txt"
    ruta_prueba_modo = carpeta / "prueba_modo.txt"

    # 1. Escribir
    with ruta_ventas.open("w", encoding="utf-8") as archivo_ventas:
        for linea in lineas_iniciales:
            archivo_ventas.write(linea + "\n")

    # 2. Añadir
    with ruta_ventas.open("a", encoding="utf-8") as archivo_ventas:
        for linea in lineas_nuevas:
            archivo_ventas.write(linea + "\n")

    # 3. Resumen en una sola pasada
    numero_ventas = 0
    total = 0.0
    venta_mas_alta = None
    codigo_mas_alto = ""

    # Recorrer el archivo línea a línea evita cargar todo el contenido en memoria.
    with ruta_ventas.open("r", encoding="utf-8") as archivo_ventas:
        for _linea in archivo_ventas:
            _codigo, importe_texto = _linea.strip().split(";")
            importe = float(importe_texto)
            numero_ventas += 1
            total += importe
            if venta_mas_alta is None or importe > venta_mas_alta:
                venta_mas_alta = importe
                codigo_mas_alto = _codigo

    print(f"Número de ventas: {numero_ventas}")
    print(f"Total: {total:.2f} €")
    print(f"Venta más alta: {codigo_mas_alto} · {venta_mas_alta:.2f} €")

    # 4. Diferencia entre "w" y "a"
    with ruta_prueba_modo.open("w", encoding="utf-8") as archivo_prueba:
        archivo_prueba.write("primera\nsegunda\ntercera\n")
    print("Tras escribir con w:", ruta_prueba_modo.read_text(encoding="utf-8").strip())

    # "w" vuelve a crear el archivo y elimina el contenido anterior.
    with ruta_prueba_modo.open("w", encoding="utf-8") as archivo_prueba:
        archivo_prueba.write("nueva\n")
    print("Tras volver a escribir con w:", ruta_prueba_modo.read_text(encoding="utf-8").strip())

    # "a" conserva el contenido y escribe al final.
    with ruta_prueba_modo.open("a", encoding="utf-8") as archivo_prueba:
        archivo_prueba.write("añadida\n")
    print("Tras añadir con a:", ruta_prueba_modo.read_text(encoding="utf-8").strip())
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    Abrir un archivo existente con "w" lo trunca: se elimina todo su contenido antes de escribir.
    with gestiona automáticamente el cierre del archivo, incluso si ocurre una excepción.
    encoding="utf-8" garantiza una codificación Unicode compatible y evita problemas con acentos y otros caracteres.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · JSON: lo que se guarda no es exactamente lo que había

    *Nivel: medio · Capítulo 1.10*

    El catálogo se guarda en JSON. El diccionario `catalogo_memoria` contiene tipos
    de Python con y sin equivalente en JSON.

    **Se pide:**

    1. Guarda `catalogo_memoria` en `carpeta / "catalogo.json"` con
       `ensure_ascii=False` e `indent=2`, y muestra el texto del archivo.
    2. Recupéralo con `json.load` en `catalogo_disco`.
    3. Compara con `==` los dos diccionarios y muestra el resultado.
    4. Muestra el tipo de `etiquetas` del producto `"TS-0042"` **antes** y
       **después** de guardar, y el valor de `descuento` en ambos casos.
    5. Corrige la comparación: convierte las etiquetas recuperadas de nuevo a
       **tupla** y comprueba que ahora los dos diccionarios son iguales.

    En «Tu respuesta»: ¿qué tipos cambian al pasar por JSON y por qué? ¿Qué
    consecuencia tiene para un programa que guarda y vuelve a cargar sus datos?
    """)
    return


@app.cell
def _(carpeta, json):
    # Datos del ejercicio (no los modifiques)
    catalogo_memoria = {
        "TS-0042": {
            "nombre": "Teclado mecánico",
            "precio": 43.96,
            "etiquetas": ("oficina", "periférico"),
            "activo": True,
            "descuento": None,
        },
        "TS-0043": {
            "nombre": "Monitor 27\"",
            "precio": 186.45,
            "etiquetas": ("oficina",),
            "activo": False,
            "descuento": 0.10,
        },
    }
    ruta_catalogo = carpeta / "catalogo.json"

    # 1. Guardar y mostrar
    with ruta_catalogo.open("w", encoding="utf-8") as archivo_json:
        json.dump(catalogo_memoria, archivo_json, ensure_ascii=False, indent=2)
    print(ruta_catalogo.read_text(encoding="utf-8"))

    # 2 y 3. Recuperar y comparar
    with ruta_catalogo.open("r", encoding="utf-8") as archivo_json:
        catalogo_disco = json.load(archivo_json)
    print("¿Diccionarios iguales?", catalogo_memoria == catalogo_disco)

    # 4. Tipos antes y después
    print("Etiquetas en memoria:", type(catalogo_memoria["TS-0042"]["etiquetas"]).__name__)
    print("Etiquetas en disco:", type(catalogo_disco["TS-0042"]["etiquetas"]).__name__)
    print("Descuento en memoria:", catalogo_memoria["TS-0042"]["descuento"])
    print("Descuento en disco:", catalogo_disco["TS-0042"]["descuento"])

    # 5. Corregir la comparación
    # Las tuplas se convierten en listas al guardar en JSON.
    for datos_producto in catalogo_disco.values():
        datos_producto["etiquetas"] = tuple(datos_producto["etiquetas"])
    print("¿Iguales después de recuperar tipos?", catalogo_memoria == catalogo_disco)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    JSON cambia tuplas a listas y None a null; también conserva números, textos y booleanos con sus equivalentes.
    El programa debe validar o reconstruir los tipos propios después de cargar, porque dos estructuras pueden tener los mismos datos pero no ser iguales si cambió su tipo.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · Datos que sobreviven al cierre

    *Nivel: medio · Capítulo 1.10*

    Un programa debe **recordar** sus pedidos entre ejecuciones: guardarlos al
    terminar y cargarlos al empezar, **incluso la primera vez**, cuando el archivo
    todavía no existe.

    **Se pide:**

    1. Escribe `cargar_pedidos(ruta)`: devuelve la lista guardada en el JSON, o una
       **lista vacía** si el archivo no existe (usa `ruta.exists()`).
    2. Escribe `guardar_pedidos(ruta, pedidos)`: crea la carpeta de la ruta si no
       existe (`ruta.parent.mkdir(parents=True, exist_ok=True)`) y guarda la lista
       en JSON.
    3. Simula **dos ejecuciones** del programa con `ruta_pedidos`
       (`carpeta / "datos" / "pedidos.json"`):
       - ejecución 1: carga, añade `pedido_1` y guarda;
       - ejecución 2: carga, añade `pedido_2` y guarda.
       Muestra cuántos pedidos tiene cada carga.
    4. Comprueba con `assert` que lo que hay en disco es **igual** a lo que hay en
       memoria al final.
    5. Con `pathlib`: lista los archivos `*.json` de la carpeta `datos` con
       `glob`, **renombra** `pedidos.json` a `pedidos.bak` con `rename` y comprueba
       con `exists()` que el original ya no está. Después, bórralo con `unlink`.

    En «Tu respuesta»: ¿por qué hay que comprobar la primera ejecución? ¿Qué
    ocurriría con `json.load` sobre un archivo que no existe?
    """)
    return


@app.cell
def _(carpeta, json):
    # Datos del ejercicio (no los modifiques)
    ruta_pedidos = carpeta / "datos" / "pedidos.json"
    ruta_pedidos.unlink(missing_ok=True)  # cada ejecución de la celda empieza limpia
    pedido_1 = {"codigo": "TS-0042", "cliente": "Ana", "total": 87.92}
    pedido_2 = {"codigo": "TS-0043", "cliente": "Luis", "total": 186.45}

    def cargar_pedidos(ruta):
        """Carga una lista desde JSON o devuelve una lista vacía si no existe."""
        if not ruta.exists():
            return []
        with ruta.open("r", encoding="utf-8") as archivo_pedidos:
            return json.load(archivo_pedidos)

    def guardar_pedidos(ruta, pedidos):
        """Guarda una lista de pedidos en JSON."""
        ruta.parent.mkdir(parents=True, exist_ok=True)
        with ruta.open("w", encoding="utf-8") as archivo_pedidos:
            json.dump(pedidos, archivo_pedidos, ensure_ascii=False, indent=2)

    # 3 y 4. Dos ejecuciones simuladas
    pedidos_ejecucion_1 = cargar_pedidos(ruta_pedidos)
    print("Primera carga:", len(pedidos_ejecucion_1), "pedidos")
    pedidos_ejecucion_1.append(pedido_1)
    guardar_pedidos(ruta_pedidos, pedidos_ejecucion_1)

    pedidos_ejecucion_2 = cargar_pedidos(ruta_pedidos)
    print("Segunda carga:", len(pedidos_ejecucion_2), "pedidos")
    pedidos_ejecucion_2.append(pedido_2)
    guardar_pedidos(ruta_pedidos, pedidos_ejecucion_2)

    pedidos_finales = cargar_pedidos(ruta_pedidos)
    assert pedidos_finales == pedidos_ejecucion_2
    print("Pedidos finales:", pedidos_finales)

    # 5. pathlib: listar, renombrar y borrar
    print("Archivos JSON:", [archivo.name for archivo in ruta_pedidos.parent.glob("*.json")])
    ruta_backup = ruta_pedidos.with_suffix(".bak")
    ruta_pedidos.rename(ruta_backup)
    print("¿Existe el original?", ruta_pedidos.exists())
    ruta_backup.unlink()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    La primera ejecución debe contemplarse porque el archivo todavía no existe y no se puede asumir que hay datos previos.
    json.load sobre una ruta inexistente intenta abrirla y lanza FileNotFoundError; por eso se comprueba antes con ruta.exists().
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Excepciones y logging

    ## Ejercicio 4 · Un lote de devoluciones con datos defectuosos

    *Nivel: medio · Capítulo 1.11*

    Las devoluciones llegan en líneas con el formato
    `CÓDIGO_DEVOLUCIÓN|PEDIDO|UNIDADES|MOTIVO`. Algunas están mal formadas y el
    programa **no debe caerse**: las correctas se aceptan y las defectuosas se
    rechazan con un motivo claro.

    **Se pide:**

    1. Escribe `parsear_devolucion(linea)`, que devuelva un diccionario con
       `codigo`, `pedido`, `unidades` (`int`) y `motivo`, o lance `ValueError`
       con un **mensaje claro** si: no tiene exactamente 4 campos, las unidades no
       son un número entero, las unidades son menores que 1 o el motivo no está en
       `motivos_validos`.
       Cuando falle la conversión a `int`, relanza con `raise ... from error`.
    2. Recorre `lote_devoluciones` con `try`/`except ValueError`: guarda las
       aceptadas en `aceptadas` y las rechazadas en `rechazadas` (lista de
       parejas `(código, motivo del rechazo)`).
    3. Muestra el número de aceptadas, el de rechazadas y cada rechazo en una línea.

    En «Tu respuesta»: ¿por qué capturas `ValueError` y no `except Exception`? ¿Qué
    pasaría con una «línea» que fuese `None`, y por qué es correcto que no se
    capture?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    lote_devoluciones = [
        "DEV-001|TS-0042|2|roto",
        "DEV-002|TS-0043|abc|tarde",
        "DEV-003|TS-0044|1",
        "DEV-004|TS-0045|0|roto",
        "DEV-005|TS-0046|1|no_me_gusta",
        "DEV-006|TS-0047|3|error",
    ]
    motivos_validos = {"roto", "tarde", "error"}

    # 1. Parseo con validación
    def parsear_devolucion(linea):
        """Convierte una línea de devolución en un diccionario validado."""
        if linea is None:
            raise TypeError("La línea no puede ser None")

        campos = linea.split("|")
        if len(campos) != 4:
            raise ValueError("Formato inválido: se esperan 4 campos")

        codigo, pedido, unidades_texto, motivo = campos
        try:
            unidades = int(unidades_texto)
        except ValueError as error:
            raise ValueError("Las unidades deben ser un número entero") from error
        if unidades < 1:
            raise ValueError("Las unidades deben ser mayores o iguales que 1")
        if motivo not in motivos_validos:
            raise ValueError(f"Motivo no válido: {motivo}")

        return {
            "codigo": codigo,
            "pedido": pedido,
            "unidades": unidades,
            "motivo": motivo,
        }

    # 2 y 3. Procesar el lote
    aceptadas = []
    rechazadas = []
    for _linea in lote_devoluciones:
        try:
            aceptadas.append(parsear_devolucion(_linea))
        except ValueError as error:
            _codigo = _linea.split("|")[0] if "|" in _linea else "DESCONOCIDO"
            rechazadas.append((_codigo, str(error)))

    print(f"Aceptadas: {len(aceptadas)}")
    print(f"Rechazadas: {len(rechazadas)}")
    for _codigo_rechazo, motivo in rechazadas:
        print(f"{_codigo_rechazo}: {motivo}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    Se captura ValueError porque representa exactamente los errores esperados de validación y conversión.
    Una línea None provoca AttributeError o TypeError, no ValueError; capturar Exception ocultaría errores de programación y sería demasiado amplio.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Configuración: `else`, `finally` y excepciones propias

    *Nivel: medio · Capítulo 1.11*

    El programa lee su configuración (`iva` y `moneda`) de un archivo JSON. Tiene
    que distinguir **tres situaciones**:

    - el archivo **no existe**: es normal; se usan los valores por defecto
      `{"iva": 0.21, "moneda": "EUR"}`;
    - el archivo **no es un JSON válido** o **no tiene la clave `iva`**: es un
      error de configuración;
    - el archivo es correcto: se devuelve su contenido.

    **Se pide:**

    1. Define la excepción `ConfiguracionInvalidaError` (hereda de `Exception`).
    2. Escribe `leer_configuracion(ruta)` que distinga las tres situaciones. Para
       el JSON corrupto, relanza `ConfiguracionInvalidaError` **con `from`** para no
       perder la causa. Usa `finally` para mostrar `Lectura terminada` siempre.
    3. La celda ya contiene el código que crea cuatro archivos de prueba y los
       lee: ejecútalo y comprueba que cada caso da el resultado esperado.

    En «Tu respuesta»: ¿por qué el archivo inexistente **no** es un error y el
    JSON corrupto sí? ¿Cuándo se ejecuta `finally` y por qué no basta con poner ese
    `print` después del `try`?
    """)
    return


@app.cell
def _(carpeta, json):
    class ConfiguracionInvalidaError(Exception):
        """Indica que la configuración existe pero no es válida."""

    def leer_configuracion(ruta):
        """Carga la configuración o devuelve los valores por defecto."""
        try:
            if not ruta.exists():
                return {"iva": 0.21, "moneda": "EUR"}
            try:
                with ruta.open("r", encoding="utf-8") as archivo_config:
                    configuracion = json.load(archivo_config)
                if "iva" not in configuracion:
                    raise ConfiguracionInvalidaError("Falta la clave obligatoria 'iva'")
                return configuracion
            except json.JSONDecodeError as error:
                raise ConfiguracionInvalidaError("El archivo no contiene JSON válido") from error
        finally:
            print("Lectura terminada")

    # Código de prueba (no lo modifiques)
    casos_configuracion = {
        "no_existe.json": None,
        "valida.json": '{"iva": 0.10, "moneda": "EUR"}',
        "corrupta.json": '{"iva": 0.10, ',
        "sin_iva.json": '{"moneda": "EUR"}',
    }
    for nombre_caso, contenido_caso in casos_configuracion.items():
        ruta_caso = carpeta / nombre_caso
        ruta_caso.unlink(missing_ok=True)
        if contenido_caso is not None:
            ruta_caso.write_text(contenido_caso, encoding="utf-8")
        try:
            configuracion_caso = leer_configuracion(ruta_caso)
        except ConfiguracionInvalidaError as error_caso:
            print(f"{nombre_caso}: ERROR · {error_caso}")
        else:
            print(f"{nombre_caso}: OK · {configuracion_caso}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    La ausencia del archivo es el estado normal que permite usar configuración por defecto.
    Un JSON corrupto o incompleto impide arrancar con una configuración válida y debe notificarse como error.
    finally se ejecuta siempre, incluso después de return o una excepción; por eso garantiza el aviso al terminar la lectura.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 6 · Registrar eventos en lugar de usar `print`

    *Nivel: medio · Capítulo 1.11*

    La pasarela procesa pagos y queremos un **registro** de lo que ocurre, en un
    archivo, con niveles.

    **Se pide:**

    1. Configura `logger_pagos` (ya creado y limpio en la celda): añade un
       `FileHandler` que escriba en `ruta_log` con `utf-8`, con formato
       `%(levelname)s | %(message)s`, y fija el nivel mínimo en `INFO`.
    2. Escribe `procesar_pagos(pagos)` que, para cada pago `(pedido, importe_texto)`:
       - convierta el importe a `float`; si no es un número, registre un `ERROR`
         **con el traceback** (`logger.exception`) y pase al siguiente;
       - si el importe es `<= 0`, registre un `WARNING` («importe no positivo»);
       - si supera los 5000 €, registre un `WARNING` («importe sospechoso»);
       - en otro caso, registre un `INFO` con el pedido y el importe.
       Usa el formato `%s`/`%.2f` con argumentos, no f-strings.
    3. Procesa `pagos_del_dia` y después lee `ruta_log`: muestra cuántas líneas hay
       de cada nivel (`INFO`, `WARNING`, `ERROR`).

    En «Tu respuesta»: ¿por qué es preferible `logging` a `print` para esto? ¿Qué
    aporta `logger.exception` frente a `logger.error`? ¿Qué nivel usarías para
    «se ha usado la configuración por defecto» y por qué?
    """)
    return


@app.cell
def _(carpeta, logging):
    # Datos del ejercicio (no los modifiques)
    pagos_del_dia = [
        ("TS-0042", "45.50"),
        ("TS-0043", "abc"),
        ("TS-0044", "-3"),
        ("TS-0045", "120.00"),
        ("TS-0046", "9999"),
    ]
    ruta_log = carpeta / "pagos.log"
    ruta_log.write_text("", encoding="utf-8")

    logger_pagos = logging.getLogger("boletin3.pagos")
    logger_pagos.handlers.clear()  # evita duplicar mensajes si se ejecuta de nuevo
    logger_pagos.propagate = False

    # 1. Configuración del registro
    manejador_archivo = logging.FileHandler(ruta_log, encoding="utf-8")
    manejador_archivo.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
    logger_pagos.addHandler(manejador_archivo)
    logger_pagos.setLevel(logging.INFO)

    # 2. Procesar pagos
    def procesar_pagos(pagos):
        """Procesa pagos y registra incidencias según su nivel."""
        for pedido, importe_texto in pagos:
            try:
                importe = float(importe_texto)
            except (TypeError, ValueError):
                logger_pagos.exception("Pedido %s: importe no válido (%s)", pedido, importe_texto)
                continue

            if importe <= 0:
                logger_pagos.warning("Pedido %s: importe no positivo (%.2f)", pedido, importe)
            elif importe > 5000:
                logger_pagos.warning("Pedido %s: importe sospechoso (%.2f)", pedido, importe)
            else:
                logger_pagos.info("Pedido %s: importe %.2f", pedido, importe)

    # 3. Procesar y contar niveles
    procesar_pagos(pagos_del_dia)
    for manejador in logger_pagos.handlers:
        manejador.flush()

    contenido_log = ruta_log.read_text(encoding="utf-8")
    for nivel in ("INFO", "WARNING", "ERROR"):
        cantidad = sum(1 for linea in contenido_log.splitlines() if linea.startswith(nivel + " |"))
        print(f"{nivel}: {cantidad}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    logging permite niveles, formatos, destinos y diagnósticos persistentes; print no ofrece esa estructura.
    logger.exception añade el traceback de la excepción activa, mientras que logger.error solo registra el mensaje.
    Se ha usado la configuración por defecto usaría WARNING, porque es una recuperación inusual pero válida que conviene avisar.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Módulos y paquetes

    ## Ejercicio 7 · Un módulo, un paquete y `__name__`

    *Nivel: medio · Capítulo 1.12*

    Un módulo solo tiene sentido **entre archivos**, y en un cuaderno no hay varios.
    Por eso se usa un pequeño **laboratorio**: la celda de abajo ya define
    `crear_archivos({...})`, que guarda archivos en una carpeta, y
    `ejecutar_python(...)`, que ejecuta un programa Python aparte (como
    `uv run python archivo.py`) y devuelve lo que muestra. Imagina que estás
    escribiendo archivos en una carpeta y lanzándolos desde la terminal.

    **Se pide:**

    1. Crea `texto.py` con una función `contar_palabras(texto)` que **devuelva** un
       diccionario palabra → veces, y un bloque `if __name__ == "__main__":` que
       imprima el resultado para `"la casa es casa"`. Crea `uso.py`, que importe la
       función y la use con `"a b a"`.
    2. Ejecuta `texto.py` y `uso.py` y muestra lo que imprime cada uno.
    3. Crea un **paquete** `conversiones` con `temperatura.py`
       (`celsius_a_fahrenheit`), `longitud.py` (`km_a_millas`, con el factor
       `0.621371`) y un `__init__.py` que exponga las dos funciones con
       **importaciones relativas**. Crea `principal.py`, que importe del paquete y
       muestre `celsius_a_fahrenheit(100)` y `round(km_a_millas(10), 2)`. Ejecútalo.
    4. Crea `conversiones/informe.py` con una importación relativa
       (`from .temperatura import celsius_a_fahrenheit`) y un `print`. Ejecútalo
       **directamente** (`conversiones/informe.py`) y de la forma correcta
       (`-m conversiones.informe`). Muestra solo la **última línea** del error en el
       primer caso.

    En «Tu respuesta»: ¿por qué `uso.py` no imprime la demostración de
    `texto.py`? ¿Qué valor tiene `__name__` en cada caso? ¿Por qué falla la
    importación relativa al ejecutar el archivo «a pelo»?

    *Pista:* para escribir el código de un archivo dentro de una cadena de varias
    líneas, usa triple comilla simple (`'''...'''`). No hace falta que quites la
    sangría de la celda: `crear_archivos` la elimina antes de guardar el archivo.
    """)
    return


@app.cell
def _(carpeta, shutil, subprocess, sys, textwrap):
    # Infraestructura del laboratorio (no la modifiques)
    laboratorio = carpeta / "laboratorio"


    def crear_archivos(archivos):
        """Crea archivos {'ruta/relativa.py': 'contenido'} en el laboratorio."""
        for ruta_relativa, contenido_archivo in archivos.items():
            destino = laboratorio / ruta_relativa
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(textwrap.dedent(contenido_archivo), encoding="utf-8")


    def ejecutar_python(*argumentos):
        """Ejecuta `python <argumentos>` en el laboratorio y devuelve su salida."""
        resultado = subprocess.run(
            [sys.executable, *argumentos],
            cwd=laboratorio,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        return (resultado.stdout + resultado.stderr).strip()


    shutil.rmtree(laboratorio, ignore_errors=True)
    laboratorio.mkdir(parents=True)

    # 1 y 2. Módulo y programa que lo usa
    crear_archivos({
        "texto.py": """
        def contar_palabras(texto):
            \"\"\"Devuelve cuántas veces aparece cada palabra.\"\"\"
            frecuencias = {}
            for palabra in texto.split():
                frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
            return frecuencias

        if __name__ == "__main__":
            print(contar_palabras("la casa es casa"))
        """,
        "uso.py": """
        from texto import contar_palabras

        print(contar_palabras("a b a"))
        """,
    })
    print("texto.py:", ejecutar_python("texto.py"))
    print("uso.py:", ejecutar_python("uso.py"))

    # 3. Paquete con importaciones relativas
    crear_archivos({
        "conversiones/temperatura.py": """
        def celsius_a_fahrenheit(celsius):
            return celsius * 9 / 5 + 32
        """,
        "conversiones/longitud.py": """
        def km_a_millas(kilometros):
            return kilometros * 0.621371
        """,
        "conversiones/__init__.py": """
        from .temperatura import celsius_a_fahrenheit
        from .longitud import km_a_millas
        """,
        "principal.py": """
        from conversiones import celsius_a_fahrenheit, km_a_millas

        print(celsius_a_fahrenheit(100))
        print(round(km_a_millas(10), 2))
        """,
        "conversiones/informe.py": """
        from .temperatura import celsius_a_fahrenheit

        print(celsius_a_fahrenheit(20))
        """,
    })
    print("principal.py:", ejecutar_python("principal.py"))

    # 4. Importación relativa: ejecutar a pelo y con -m
    salida_directa = ejecutar_python("conversiones/informe.py")
    print("Ejecución directa, última línea:")
    print(salida_directa.splitlines()[-1])
    salida_modulo = ejecutar_python("-m", "conversiones.informe")
    print("Ejecución con -m:", salida_modulo)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    uso.py importa la función sin ejecutar la demostración porque esa demostración está protegida por if __name__ == "__main__".
    Como programa principal, __name__ vale "__main__"; al ser importado vale el nombre del módulo, como "texto".
    Al ejecutar un archivo dentro de un paquete a pelo, Python no conoce el paquete como módulo padre y no puede resolver una importación relativa.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Programación orientada a objetos

    ## Ejercicio 8 · La tarjeta de fidelidad

    *Nivel: medio · Capítulo 1.13*

    TechShop da **1 punto por cada euro** gastado. Los puntos nunca pueden ser
    negativos ni canjearse si no hay suficientes. Modela una tarjeta con una
    **clase**.

    **Se pide:** escribe la clase `TarjetaFidelidad` con:

    - un atributo de **clase** `PUNTOS_POR_EURO = 1`;
    - `__init__(self, titular, puntos=0)`: guarda el titular y los puntos;
    - `puntos` como **propiedad**, con un *setter* que lance `ValueError` si el
      valor es negativo o no es un entero. La validación debe aplicarse también
      **al crear** la tarjeta;
    - `acumular(self, importe)`: suma los puntos del importe (la parte entera de
      `importe * PUNTOS_POR_EURO`) y lanza `ValueError` si el importe no es
      positivo;
    - `canjear(self, cantidad)`: resta puntos y devuelve los que quedan; lanza
      `ValueError` con un mensaje claro si no hay suficientes;
    - `resumen(self)`: devuelve `"<titular>: <puntos> puntos"`.

    **Comprueba** tu clase con una tarjeta de `"Ana"`: acumula 45,50 €, canjea 20 y
    muestra el resumen; después intenta canjear 100, crear una tarjeta con
    `puntos=-5` y asignar `tarjeta.puntos = -1`, mostrando el mensaje de cada error
    (cada intento en su `try`/`except`).

    En «Tu respuesta»: ¿por qué `puntos` es una propiedad y no un atributo
    normal? ¿Qué es `self`? ¿Qué diferencia hay entre `PUNTOS_POR_EURO` y
    `titular`?
    """)
    return


@app.cell
def _():
    # Tu clase
    class TarjetaFidelidad:
        """Representa los puntos acumulados por un titular."""
        PUNTOS_POR_EURO = 1

        def __init__(self, titular, puntos=0):
            self.titular = titular
            self.puntos = puntos

        @property
        def puntos(self):
            return self._puntos

        @puntos.setter
        def puntos(self, valor):
            if not isinstance(valor, int) or isinstance(valor, bool):
                raise ValueError("Los puntos deben ser un número entero")
            if valor < 0:
                raise ValueError("Los puntos no pueden ser negativos")
            self._puntos = valor

        def acumular(self, importe):
            """Añade puntos equivalentes a la parte entera del importe."""
            if importe <= 0:
                raise ValueError("El importe debe ser positivo")
            puntos_nuevos = int(importe * self.PUNTOS_POR_EURO)
            self.puntos = self.puntos + puntos_nuevos

        def canjear(self, cantidad):
            """Resta una cantidad de puntos si existe saldo suficiente."""
            if cantidad > self.puntos:
                raise ValueError("No hay suficientes puntos para canjear")
            self.puntos = self.puntos - cantidad
            return self.puntos

        def resumen(self):
            return f"{self.titular}: {self.puntos} puntos"

    # Comprobaciones
    tarjeta = TarjetaFidelidad("Ana")
    tarjeta.acumular(45.50)
    tarjeta.canjear(20)
    print(tarjeta.resumen())

    try:
        tarjeta.canjear(100)
    except ValueError as error:
        print(error)

    try:
        TarjetaFidelidad("Ana", puntos=-5)
    except ValueError as error:
        print(error)

    try:
        tarjeta.puntos = -1
    except ValueError as error:
        print(error)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    puntos es una propiedad para centralizar y aplicar la validación tanto al crear como al modificar el atributo.
    self es la referencia a la instancia concreta sobre la que se ejecuta el método.
    PUNTOS_POR_EURO pertenece a la clase y se comparte; titular pertenece a cada instancia y puede tener un valor distinto.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 9 · El ticket de soporte: `Enum`, `dataclass` y composición

    *Nivel: medio · Capítulo 1.13*

    Modela un ticket de soporte con estas piezas:

    1. `Prioridad`: `Enum` con `BAJA`, `MEDIA` y `ALTA`.
    2. `EstadoTicket`: `Enum` con `ABIERTO`, `EN_CURSO` y `CERRADO`.
    3. `Comentario`: `dataclass` **inmutable** (`frozen=True`) con `autor` y
       `texto`; en `__post_init__` debe lanzar `ValueError` si el texto está vacío
       o solo tiene espacios.
    4. `Ticket(codigo, asunto, prioridad=Prioridad.MEDIA)`, que **tiene** una lista
       de comentarios (composición) y empieza en `ABIERTO`:
       - `comentar(comentario)`: añade el comentario; `ValueError` si el ticket está
         `CERRADO`;
       - `avanzar()`: pasa de `ABIERTO` a `EN_CURSO` y de `EN_CURSO` a `CERRADO`;
         `ValueError` si ya está cerrado;
       - propiedad `es_urgente`: `True` si la prioridad es `ALTA` y el ticket no
         está cerrado.

    **Comprueba:** crea un ticket de prioridad `ALTA`, añade un comentario, avanza
    dos veces y muestra el estado y `es_urgente` en cada paso. Después intenta
    avanzar de nuevo, comentar en un ticket cerrado, crear un comentario vacío y
    modificar `comentario.texto`, mostrando el mensaje de cada error.

    En «Tu respuesta»: ¿por qué un `Enum` y no cadenas sueltas? ¿Por qué
    `Comentario` es `frozen`? ¿Por qué `Ticket` **tiene** comentarios en lugar de
    **ser** un comentario (herencia)?
    """)
    return


@app.cell
def _(dataclass, Enum):
    # Tus clases
    class Prioridad(Enum):
        BAJA = "baja"
        MEDIA = "media"
        ALTA = "alta"

    class EstadoTicket(Enum):
        ABIERTO = "abierto"
        EN_CURSO = "en curso"
        CERRADO = "cerrado"

    @dataclass(frozen=True)
    class Comentario:
        autor: str
        texto: str

        def __post_init__(self):
            if not self.texto or not self.texto.strip():
                raise ValueError("El texto del comentario no puede estar vacío")

    class Ticket:
        """Agrupa comentarios y controla el estado de una incidencia."""

        def __init__(self, codigo, asunto, prioridad=Prioridad.MEDIA):
            self.codigo = codigo
            self.asunto = asunto
            self.prioridad = prioridad
            self.comentarios = []
            self.estado = EstadoTicket.ABIERTO

        def comentar(self, comentario):
            if self.estado == EstadoTicket.CERRADO:
                raise ValueError("No se puede comentar un ticket cerrado")
            self.comentarios.append(comentario)

        def avanzar(self):
            if self.estado == EstadoTicket.CERRADO:
                raise ValueError("El ticket ya está cerrado")
            if self.estado == EstadoTicket.ABIERTO:
                self.estado = EstadoTicket.EN_CURSO
            elif self.estado == EstadoTicket.EN_CURSO:
                self.estado = EstadoTicket.CERRADO

        @property
        def es_urgente(self):
            return self.prioridad == Prioridad.ALTA and self.estado != EstadoTicket.CERRADO

    # Comprobaciones
    ticket = Ticket("TK-001", "Fallo de acceso", Prioridad.ALTA)
    ticket.comentar(Comentario("Ana", "No puedo iniciar sesión"))
    print("Estado inicial:", ticket.estado.value, "· urgente:", ticket.es_urgente)

    ticket.avanzar()
    print("Estado avanzado:", ticket.estado.value, "· urgente:", ticket.es_urgente)
    ticket.avanzar()
    print("Estado final:", ticket.estado.value, "· urgente:", ticket.es_urgente)

    try:
        ticket.avanzar()
    except ValueError as error:
        print(error)

    try:
        ticket.comentar(Comentario("Luis", "Otro comentario"))
    except ValueError as error:
        print(error)

    try:
        Comentario("Ana", "   ")
    except ValueError as error:
        print(error)

    comentario_modificable = Comentario("Luis", "Texto válido")
    try:
        comentario_modificable.texto = "Cambio"
    except Exception as error:
        print(type(error).__name__, "·", error)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    Los Enum restringen los valores posibles y evitan errores causados por cadenas con faltas o variantes distintas.
    frozen=True impide modificar comentarios una vez creados y hace más segura su inmutabilidad.
    Ticket contiene una lista de comentarios; no es un tipo de comentario. La composición expresa correctamente esta relación.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · Exportadores de informes (ejercicio integrador)

    *Nivel: integrador · Capítulos 1.10 a 1.13*

    TechShop necesita exportar el informe del día en varios formatos y poder
    **añadir formatos nuevos sin tocar el código que los usa**.

    **Se pide:**

    1. Clase base `Exportador`, con un atributo de clase `extension` (por defecto
       `"\"`), un método `serializar(self, datos)` que **lance
       `NotImplementedError`** y un método `exportar(self, datos, ruta_base)` que
       calcule la ruta con `ruta_base.with_suffix(self.extension)`, escriba en ella
       el texto de `serializar(datos)` (`utf-8`) y **devuelva** la ruta.
    2. Tres subclases que **sobrescriban** `extension` y `serializar`:
       - `ExportadorJSON` (`.json`): `json.dumps(datos, ensure_ascii=False, indent=2)`;
       - `ExportadorCSV` (`.csv`): primera línea con las claves separadas por `;` y
         una línea por registro con los valores separados por `;`;
       - `ExportadorTexto` (`.txt`): una línea por registro con el formato
         `código · cliente · total €`.
    3. Una subclase `ExportadorPDF` con `extension = ".pdf"` que **no** implemente
       `serializar` (es un formato todavía no disponible).
    4. `exportar_todo(exportadores, datos, ruta_base)`: recorre los exportadores,
       llama a `exportar` **sin usar `isinstance`** y devuelve la lista de rutas
       creadas. Si un exportador lanza `NotImplementedError`, muestra
       `Formato no disponible: <extensión>` y **sigue** con el siguiente.
    5. Ejecuta `exportar_todo` con los cuatro exportadores sobre `datos_informe` y
       muestra, de cada archivo creado, su nombre y su número de líneas.

    En «Tu respuesta»: ¿dónde está el polimorfismo en tu solución? ¿Qué habría que
    cambiar en `exportar_todo` para añadir un exportador a Markdown?
    """)
    return


@app.cell
def _(carpeta, json):
    # Datos del ejercicio (no los modifiques)
    datos_informe = [
        {"codigo": "TS-0042", "cliente": "Ana", "total": 87.92},
        {"codigo": "TS-0043", "cliente": "Luis", "total": 186.45},
        {"codigo": "TS-0044", "cliente": "Marta", "total": 82.5},
    ]
    ruta_informe = carpeta / "informe"

    class Exportador:
        """Interfaz común para todos los formatos de exportación."""
        extension = ""

        def serializar(self, datos):
            raise NotImplementedError

        def exportar(self, datos, ruta_base):
            ruta = ruta_base.with_suffix(self.extension)
            ruta.write_text(self.serializar(datos), encoding="utf-8")
            return ruta

    class ExportadorJSON(Exportador):
        extension = ".json"

        def serializar(self, datos):
            return json.dumps(datos, ensure_ascii=False, indent=2)

    class ExportadorCSV(Exportador):
        extension = ".csv"

        def serializar(self, datos):
            if not datos:
                return ""
            claves = list(datos[0].keys())
            lineas = [";".join(claves)]
            for registro in datos:
                lineas.append(";".join(str(registro[clave]) for clave in claves))
            return "\n".join(lineas)

    class ExportadorTexto(Exportador):
        extension = ".txt"

        def serializar(self, datos):
            return "\n".join(
                f"{registro['codigo']} · {registro['cliente']} · {registro['total']} €"
                for registro in datos
            )

    class ExportadorPDF(Exportador):
        extension = ".pdf"

    def exportar_todo(exportadores, datos, ruta_base):
        """Exporta con cada exportador disponible sin comprobar tipos concretos."""
        rutas_creadas = []
        for exportador in exportadores:
            try:
                rutas_creadas.append(exportador.exportar(datos, ruta_base))
            except NotImplementedError:
                print(f"Formato no disponible: {exportador.extension}")
        return rutas_creadas

    # Ejecución
    exportadores = [ExportadorJSON(), ExportadorCSV(), ExportadorTexto(), ExportadorPDF()]
    rutas = exportar_todo(exportadores, datos_informe, ruta_informe)
    for ruta in rutas:
        numero_lineas = len(ruta.read_text(encoding="utf-8").splitlines())
        print(f"{ruta.name}: {numero_lineas} líneas")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Tu respuesta

    El polimorfismo está en llamar a exportar y serializar sobre objetos distintos sin comprobar su clase concreta.
    Para Markdown solo habría que crear una clase ExportadorMarkdown con su extensión y método serializar, e incluirla en la lista.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Antes de entregar

    - [ ] He rellenado `alumno` al principio.
    - [ ] No queda ninguna celda con error.
    - [ ] He escrito la respuesta en las celdas «Tu respuesta» donde se pide.
    - [ ] Mis funciones y clases tienen docstring y nombres descriptivos.
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
