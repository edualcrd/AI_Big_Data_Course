# Cargamos librerias propias de python
from collections import deque
from heapq import heappop, heappush
from itertools import count
from time import perf_counter

# Insertamos el Grafo. Cada nodo tiene un vecino que los separa la distancia.
# Al terminar el archivo he encontrado unos errores de compilación que no sabía resolver y los he resuelto con Copilot. Ha añadido varios parametros "_," y lo ha podido resolver.

ruta_coste_euclideo = {
        "IES Punta del Verde":{
            "Estadio Benito Villamarín": 685,
            "Pabellón de México": 1600
            },
        "Estadio Benito Villamarín": {
            "IES Punta del Verde": 685,
            "Hospital Virgen del Rocío": 546
            },
        "Pabellón de México": {
            "IES Punta del Verde": 1600,
            "Hospital Virgen del Rocío": 1110,
            "Plaza de España": 891,
            "Palacio de San Telmo": 1240
            },
        "Palacio de San Telmo": {
            "Pabellón de México": 1240,
            "Plaza de Cuba": 379,
            "Puente de Triana": 1000,
            "Plaza de España": 697
            },
        "Plaza de Cuba": {
            "Parque de los Príncipes": 732,
            "Palacio de San Telmo": 379
            },
        "Estadio La Cartuja ": {
            "Torre Sevilla": 2940,
            "Puente de la Barqueta": 1540,
            "Glorieta Olímpica": 1460
            },
        "Puente de la Barqueta": {
            "Estadio La Cartuja ": 1540,
            "Malandar": 699,
            "Parlamento de Andalucía": 790
            },
        "Puente de Triana":{
            "Palacio de San Telmo": 1000,
            "Plaza de Armas": 580,
            "Torre Sevilla": 890
            },
        "Parque de los Príncipes": {
            "Plaza de Cuba": 732,
            "Torre Sevilla": 1720
            },
        "Torre Sevilla": {
            "Parque de los Príncipes": 1720,
            "Puente de Triana": 890,
            "Estadio La Cartuja ": 2940
            },
        "Plaza de Armas": {
            "Malandar": 799,
            "Puente de Triana": 580
            },
        "Hospital Virgen del Rocío": {
            "Avenida de la paz": 1290,
            "Pabellón de México": 1110,
            "Estadio Benito Villamarín": 546
            },
        "Plaza de España": {
            "Sta. Justa": 1930,
            "Pabellón de México": 891,
            "Palacio de San Telmo": 697
            },
        "Nervión Plaza": {
            "Sta. Justa": 871,
            "Avenida de la paz": 1660
            },
        "Sta. Justa": {
            "Nervión Plaza": 871,
            "Plaza de España": 1930,
            "Pandora": 1810,
            "Parlamento de Andalucía": 790
            },
        "Parlamento de Andalucía": {
            "Sta. Justa": 790,
            "Pandora": 2320,
            "Puente de la Barqueta": 790
            },
        "Glorieta Olímpica": {
            "Pandora": 2480,
            "Estadio La Cartuja ": 1460
            },
        "Avenida de la paz": {
            "Hospital Virgen del Rocío": 1290,
            "Nervión Plaza": 1660
            },
        "Pandora": {
            "Sta. Justa": 1810,
            "Parlamento de Andalucía": 2320,
            "Glorieta Olímpica": 2480
            },
        "Malandar": {
            "Plaza de Armas": 799,
            "Puente de la Barqueta": 699
            }
}

# Insertamos la heuristica que tenemos en el grafo.py. Sería la distancia estimada hacia el destino.
heuristica_distancia_euclidea = {
    "IES Punta del Verde": 4500,
    "Estadio Benito Villamarín": 5000,
    "Pabellón de México": 3800,
    "Palacio de San Telmo": 3100,
    "Plaza de Cuba": 3400,
    "Estadio La Cartuja ": 0,  # Es 0 porque La Cartuja es nuestro destino
    "Puente de la Barqueta": 1540,
    "Puente de Triana": 2900,
    "Parque de los Príncipes": 3800,
    "Torre Sevilla": 2940,
    "Plaza de Armas": 2500,
    "Hospital Virgen del Rocío": 4600,
    "Plaza de España": 3500,
    "Nervión Plaza": 3000,
    "Sta. Justa": 2200,
    "Parlamento de Andalucía": 1800,
    "Glorieta Olímpica": 1460,
    "Avenida de la paz": 4800,
    "Pandora": 1000,
    "Malandar": 2200
}

INICIO = "IES Punta del Verde"
OBJETIVO = "Estadio La Cartuja "

# Voy a construir 3 funciones auxiliares que me van a ayudar a desarrollar la actividad.

# 1. Reconstruimos el camino desde el inicio usando el diccionario de padres.
# El diccionario `padres` debe contener todos los nodos del camino desde el inicio (ies punta del vede) hasta el objetivo (la cartuja) donde el nodo inicial debe estar mapeado a `None`
def reconstruir_camino(padres, objetivo):
    camino = []
    actual = objetivo

    while actual is not None:
        camino.append(actual)
        actual = padres[actual]

    camino.reverse()
    return camino

# 2. Con esta función sumamos las distancias de las aristas que forman el camino.
def calcular_coste(camino, grafo):
    if not camino or len(camino) == 1:
        return 0

    return sum(
        grafo[camino[i]][camino[i + 1]]
        for i in range(len(camino) - 1)
    )

# 3. Devolvemos los datos de un algoritmo con un formato común.
def preparar_resultado(nombre, camino, explorados, tiempo_ms, grafo):

    coste = calcular_coste(camino, grafo) if camino else None

    return {
        "algoritmo": nombre, 
        "camino": camino,
        "coste": coste,
        "explorados": explorados,
        "tiempo_ms": tiempo_ms
    }

# Ahora empezamos con las búsquedas:

# Búsqueda en anchura (BFS)
# Utilizamos el método FIFO para explorar por niveles. Encontramos el camino con menos número de aristas, no tiene porqué el de menor distancia total cuando las aristas tienen pesos distintos.

def bfs(grafo, inicio, objetivo):
    comienzo = perf_counter()
    cola = deque([inicio])
    padres = {inicio: None}
    explorados = 0

    while cola:
        actual = cola.popleft()
        explorados += 1

        if actual == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return preparar_resultado(
                "BFS", camino, explorados, (perf_counter() - comienzo) * 1000, grafo
            )

        for vecino in grafo[actual]:
            if vecino not in padres:
                padres[vecino] = actual
                cola.append(vecino)

    return preparar_resultado(
        "BFS", None, explorados, (perf_counter() - comienzo) * 1000, grafo
    )


# Búsqueda en profundidad (DFS)
# EXploramos la rama hasta el fondo para después cuando terminemos volver al inicio. Utilizamos un conjunto de visitados para evitar ciclos.

def dfs(grafo, inicio, objetivo):
    comienzo = perf_counter()

    pila = [inicio]
    padres = {inicio: None}
    visitados = set()
    explorados = 0

    while pila:
        actual = pila.pop()

        if actual in visitados:
            continue

        visitados.add(actual)
        explorados += 1

        if actual == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return preparar_resultado(
                "DFS", camino, explorados, (perf_counter() - comienzo) * 1000, grafo

            )

        # Ahora insertamos en orden inverso para respetar en la exploración el mismo orden de vecinos que aparece en el dicc.
        for vecino in reversed(list(grafo[actual])):
            if vecino not in visitados and vecino not in padres:
                padres[ vecino] = actual
                pila.append(vecino)

    return preparar_resultado(
        "DFS", None, explorados, (perf_counter() - comienzo) * 1000, grafo
    )


# Búsqueda de coste uniforme (UCS)
# Expande primero el nodo que tenga el menor coste acumulado g(n). Con pesos no negativos, encuentra el camino de coste mínimo.

def ucs(grafo, inicio, objetivo):

    comienzo = perf_counter()
    contador = count()
    frontera = []
    heappush (frontera, (0, next(contador), inicio))

    costes = {inicio: 0}
    padres = {inicio: None}
    explorados = 0
    expandidos = set()

    while frontera:
        coste_actual, _, actual = heappop(frontera)


        # Aquí descartamos entradas antiguas de la cola de prioridad.
        if coste_actual != costes.get(actual):
            continue
        if actual in expandidos:
            continue

        expandidos.add(actual)
        explorados += 1

        if actual == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return preparar_resultado(
                "UCS", camino, explorados, (perf_counter() - comienzo) * 1000, grafo)

        for vecino, coste_arista in grafo[actual].items():
            nuevo_coste = coste_actual + coste_arista

            if nuevo_coste < costes.get(vecino, float("inf")):
                costes[vecino] = nuevo_coste
                padres[vecino] = actual
                heappush(frontera, (nuevo_coste, next(contador), vecino))

    return preparar_resultado(
        "UCS", None, explorados, (perf_counter() - comienzo) * 1000, grafo
    )

# Búsqueda voraz (Greedy Best-First Search)
# Seleccionamos el nodo que esté más cerca al objetivo según la heurística (h(n)). No tenemos en cuenta el coste acumulado del camino.

def greedy(grafo,heuristica, inicio, objetivo): 
    comienzo = perf_counter()
    contador = count()

    frontera = []
    heappush(frontera, (heuristica[inicio], next(contador), inicio))

    padres = {inicio: None}
    visitados = set()
    explorados = 0

    while frontera:
        _, _, actual = heappop(frontera)

        if actual in visitados:
            continue

        visitados.add(actual)
        explorados += 1

        if actual == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return preparar_resultado(
                "Greedy", camino, explorados, (perf_counter() - comienzo) * 1000, grafo
            )

        for vecino in grafo[actual]:
            if vecino not in visitados and vecino not in padres:
                padres[vecino] = actual
                heappush(
                    frontera,
                    (heuristica[vecino], next(contador), vecino)
                )

    return preparar_resultado(
        "Greedy", None, explorados,(perf_counter() - comienzo) * 1000, grafo)


# Búsqueda A*
# Prioriza f(n) = g(n) + h(n):
    # - g(n): coste real desde el inicio.
    # - h(n): coste estimado hasta el objetivo.

def a_estrella (grafo, heuristica, inicio, objetivo):
    comienzo = perf_counter()
    contador = count()

    frontera = []
    heappush( frontera, (heuristica[inicio], 0, next(contador), inicio))

    costes = {inicio: 0}
    padres = {inicio: None}
    explorados = 0
    mejor_coste_expandido = {}

    while frontera:
        f_actual, g_actual, _, actual = heappop(frontera)

        # Con esto ignoramos entradas obsoletas si se encontró un coste mejor.
        if g_actual != costes.get(actual):
            continue
        # Si aparece una ruta mejor a un nodo que ya se ha expandido, se reabre.
        if g_actual >= mejor_coste_expandido.get(actual, float("inf")):
            continue

        mejor_coste_expandido[actual] = g_actual
        explorados += 1

        if actual == objetivo:
            camino = reconstruir_camino(padres, objetivo)
            return preparar_resultado(
                "A*", camino, explorados,
                (perf_counter() - comienzo) * 1000, grafo
            )

        for vecino, coste_arista in grafo[actual].items():
            nuevo_g = g_actual + coste_arista

            if nuevo_g < costes.get(vecino, float("inf")):
                costes[vecino] = nuevo_g
                padres[vecino] = actual
                nuevo_f = nuevo_g + heuristica[vecino]
                heappush(
                    frontera,
                    (nuevo_f, nuevo_g, next(contador), vecino)
                )

    return preparar_resultado(
        "A*", None, explorados,
        (perf_counter() - comienzo) * 1000, grafo
    )

# Ejecutamos y comparamos
def mostrar_resultados(resultados):
    #Imprime una tabla comparativa en la terminal.
    encabezados = (
        f"{'Algoritmo':<10} | {'Camino encontrado':<105} | "
        f"{'Coste (m)':>10} | {'Explorados':>10} | {'Tiempo (ms)':>12}"
    )
    print("\n" + encabezados)
    print("-" * len(encabezados))

    for resultado in resultados:
        if resultado["camino"]:
            camino_txt = " -> ".join(resultado["camino"])
            coste_txt = f"{resultado['coste']:.0f}"
        else:
            camino_txt = "No se encontró camino"
            coste_txt = "-"

        print(
            f"{resultado['algoritmo']:<10} | "
            f"{camino_txt:<105} | "
            f"{coste_txt:>10} | "
            f"{resultado['explorados']:>10} | "
            f"{resultado['tiempo_ms']:>12.6f}"
        )

# Comprobaciones para detectar errores en los nombres de los nodos.
def main():
    if INICIO not in ruta_coste_euclideo:
        raise ValueError(f"El nodo inicial no existe: {INICIO}")
    if OBJETIVO not in ruta_coste_euclideo:
        raise ValueError(f"El nodo objetivo no existe: {OBJETIVO}")

    resultados = [
        bfs(ruta_coste_euclideo, INICIO, OBJETIVO),
        dfs(ruta_coste_euclideo, INICIO, OBJETIVO),
        ucs(ruta_coste_euclideo, INICIO, OBJETIVO),
        greedy(ruta_coste_euclideo, heuristica_distancia_euclidea, INICIO, OBJETIVO),
        a_estrella( ruta_coste_euclideo, heuristica_distancia_euclidea,INICIO, OBJETIVO)
    ]
    print(f"Origen:  {INICIO}")
    print(f"Destino: {OBJETIVO.strip()}")
    mostrar_resultados(resultados)

    print("\nDetalle de los caminos:")
    for resultado in resultados:
        print(f"\n{resultado['algoritmo']}:")
        if resultado["camino"]:
            print("  " + " -> ".join(resultado["camino"]))
            print(f"  Distancia total: {resultado['coste']} metros")
        else:
            print("  No se encontró una ruta.")


if __name__ == "__main__":
    main()
