# Proyecto 3: RutaCorta Dijkstra — Grafo Ponderado y Camino Mínimo 🗺️📍

## Ubicación del Proyecto
- **Carpeta:** `C:\EstructDat\EstructurasLab\03_estructuras_no_lineales\`
- **Archivos:**
  - `BRIEF_3_NO_LINEALES.md` (este documento de especificaciones).
  - `main.py` (aplicación principal en Python + NiceGUI).

## Objetivo
Crear una aplicación educativa en Python que visualice una de las **Estructuras de Datos No Lineales** más relevantes en sistemas de navegación, logística y enrutamiento de redes: un **Grafo Ponderado No Dirigido** resuelto mediante el **Algoritmo de Dijkstra** (**RutaCorta Dijkstra**).

A diferencia de un recorrido en anchura (BFS, que asume que todas las conexiones cuestan lo mismo), en un **grafo ponderado** cada arista posee un peso numérico (distancia en kilómetros). El algoritmo de Dijkstra explora progresivamente los vértices más cercanos desde el origen y aplica la **relajación de aristas** (`si dist[u] + peso(u, v) < dist[v]`) hasta garantizar la ruta de menor costo acumulado hacia el destino.

---

## Tecnología
- Python 3.10 o superior (ejecutado desde el entorno virtual `C:\EstructDat\.venv`).
- **NiceGUI** para la interfaz web interactiva (se abre en `http://127.0.0.1:8080`).
- Grabación previa de estados discretos (`historial`) y reproducción paso a paso mediante `ui.timer`.
- Sin librerías externas de grafos (únicamente `nicegui` y bibliotecas estándar como `heapq`).
- Código organizado y comentado en español.

---

## Diseño visual
- Tema oscuro técnico en tonos pizarra (`slate`), cielo (`sky`), esmeralda (`emerald`), ámbar (`amber`) e índigo (`indigo`).
- Título: **RutaCorta Dijkstra — Grafo Ponderado y Camino Mínimo**.
- Cabecera con indicadores en vivo del paso actual de exploración y el costo total mínimo calculado (`Costo óptimo: X km`).
- **Barra de Control:**
  - Selectores de **Ciudad Origen** y **Ciudad Destino**.
  - Botones de reproducción: **Iniciar Auto / Pausar**, **Anterior (`⏮`)**, **Siguiente (`⏭`)** y **Reiniciar**.
- **Área Principal dividida en 2 columnas:**
  - **Mapa Topológico en SVG (8 columnas):** Dibuja los nodos (ciudades) y las aristas ponderadas con su etiqueta de kilómetros. Ilumina en **ámbar** el nodo actual evaluado, en **cielo** los nodos ya visitados/cerrados y en **esmeralda** la ruta óptima reconstruida al finalizar.
  - **Tabla de Distancias de Dijkstra (4 columnas):** Muestra en vivo para cada vértice su distancia mínima acumulada (`dist[v]`), su nodo predecesor (`previo[v]`) y su estado (`Pendiente`, `Evaluando` o `Visitado`).

---

## Algoritmo: mantenerlo básico
La estructura del grafo debe representarse mediante un **diccionario de listas de adyacencia** (`{nodo: [(vecino, peso), ...]}`), implementando Dijkstra con una cola de prioridad (`heapq`):

```python
import heapq

def dijkstra(grafo, origen, destino):
    distancias = {nodo: float("inf") for nodo in grafo}
    previos = {nodo: None for nodo in grafo}
    distancias[origen] = 0
    cola_prioridad = [(0, origen)]
    visitados = set()

    while cola_prioridad:
        dist_actual, u = heapq.heappop(cola_prioridad)
        if u in visitados:
            continue
        visitados.add(u)

        if u == destino:
            break

        for vecino, peso in grafo[u]:
            if vecino not in visitados:
                nueva_dist = dist_actual + peso
                # Relajación de arista
                if nueva_dist < distancias[vecino]:
                    distancias[vecino] = nueva_dist
                    previos[vecino] = u
                    heapq.heappush(cola_prioridad, (nueva_dist, vecino))

    return distancias, previos
```

---

## Requisitos de código
- Mantener todo el código ejecutable en un único archivo `main.py` autocontenido dentro de `EstructurasLab\03_estructuras_no_lineales`.
- Separar la lógica en `GrafoPonderado` y `MotorDijkstra` (sin código de pantalla) y la vista en `construir_interfaz` (NiceGUI).
- Comentar en español la lista de adyacencia, la cola de prioridad (`heapq`), la relajación de aristas y la reconstrucción inversa de la ruta óptima.

---

## Instrucciones para el Agente de IA (freebuff)

> **Copia y entrega este bloque a tu agente de IA dentro de la carpeta `EstructurasLab\03_estructuras_no_lineales`:**
>
> "Actúa como un desarrollador senior de Python e instructor de estructuras de datos. Lee el archivo `BRIEF_3_NO_LINEALES.md` en esta carpeta (`03_estructuras_no_lineales`) y construye la aplicación completa en **Python** y **NiceGUI**.
>
> Reglas obligatorias:
> 1. Implementa las clases `GrafoPonderado` (usando diccionario de listas de adyacencia) y `MotorDijkstra` (usando `heapq`), grabando cada paso de selección de nodo y relajación de arista en una lista `historial`.
> 2. En la interfaz con NiceGUI y `ui.timer`, renderiza el grafo ponderado mediante `<svg>` mostrando los pesos en cada arista, iluminando el nodo actual en ámbar, los visitados en cielo y la ruta óptima final en esmeralda.
> 3. Incluye selectores de origen/destino, controles de reproducción paso a paso y una tabla lateral en vivo con las distancias mínimas y nodos predecesores."