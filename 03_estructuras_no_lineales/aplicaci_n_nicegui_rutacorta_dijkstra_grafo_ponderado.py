"""
RutaCorta Dijkstra — Grafo Ponderado y Camino Mínimo (Python + NiceGUI)
=======================================================================
Proyecto 3 de EstructurasLab (Carpeta: EstructurasLab/03_estructuras_no_lineales/main.py)
Implementación pura de un Grafo Ponderado mediante listas de adyacencia y
búsqueda de ruta óptima usando el Algoritmo de Dijkstra con cola de prioridad.

Estructura del archivo:
1. Lógica pura (`GrafoPonderado`, `PasoDijkstra`, `MotorDijkstra`): administra
   vértices, aristas ponderadas, relajación de distancias y reconstrucción de ruta.
2. Interfaz gráfica (`construir_interfaz`): diagrama topológico en `<svg>`,
   tabla de distancias en vivo, selectores de origen/destino y control con `ui.timer`.

Ejecución desde C:\\EstructDat (con .venv activo):
    python EstructurasLab/03_estructuras_no_lineales/main.py
"""

from dataclasses import dataclass
import heapq
from typing import Dict, List, Tuple, Optional, Set, Any
from nicegui import ui


# =====================================================================
# 1. CAPA DE ESTRUCTURA DE DATOS (Lógica pura - Grafo Ponderado)
# =====================================================================

class GrafoPonderado:
    """Grafo no dirigido con pesos positivos representado por listas de adyacencia."""

    def __init__(self) -> None:
        self.adyacencia: Dict[str, List[Tuple[str, int]]] = {}
        self.coordenadas: Dict[str, Tuple[int, int]] = {}
        self.nombres_completos: Dict[str, str] = {}
        self.aristas_unicas: List[Tuple[str, str, int]] = []

    def agregar_vertice(self, codigo: str, nombre: str, x: int, y: int) -> None:
        if codigo not in self.adyacencia:
            self.adyacencia[codigo] = []
        self.coordenadas[codigo] = (x, y)
        self.nombres_completos[codigo] = nombre

    def agregar_arista(self, origen: str, destino: str, peso: int) -> None:
        if origen not in self.adyacencia or destino not in self.adyacencia:
            return
        self.adyacencia[origen].append((destino, peso))
        self.adyacencia[destino].append((origen, peso))
        self.aristas_unicas.append((origen, destino, peso))

    def vertices(self) -> List[str]:
        return list(self.adyacencia.keys())


@dataclass
class PasoDijkstra:
    """Instantánea discreta de un estado durante la ejecución de Dijkstra."""
    paso: int
    nodo_actual: Optional[str]
    arista_evaluada: Optional[Tuple[str, str]]
    visitados: Set[str]
    distancias: Dict[str, float]
    previos: Dict[str, Optional[str]]
    ruta_final: List[str]
    completado: bool
    descripcion: str


class MotorDijkstra:
    """Ejecuta el Algoritmo de Dijkstra y captura cada relajación paso a paso."""

    def __init__(self, grafo: GrafoPonderado, origen: str, destino: str) -> None:
        self.grafo = grafo
        self.origen = origen
        self.destino = destino
        self.historial: List[PasoDijkstra] = []
        self._ejecutar()

    def _reconstruir_ruta(self, previos: Dict[str, Optional[str]]) -> List[str]:
        ruta: List[str] = []
        actual: Optional[str] = self.destino
        while actual is not None:
            ruta.append(actual)
            actual = previos[actual]
        ruta.reverse()
        if ruta and ruta[0] == self.origen:
            return ruta
        return []

    def _ejecutar(self) -> None:
        vertices = self.grafo.vertices()
        distancias: Dict[str, float] = {v: float("inf") for v in vertices}
        previos: Dict[str, Optional[str]] = {v: None for v in vertices}
        distancias[self.origen] = 0.0

        visitados: Set[str] = set()
        cola_prioridad: List[Tuple[float, str]] = [(0.0, self.origen)]
        paso_num = 0

        self.historial.append(
            PasoDijkstra(
                paso=paso_num,
                nodo_actual=self.origen,
                arista_evaluada=None,
                visitados=set(),
                distancias=dict(distancias),
                previos=dict(previos),
                ruta_final=[],
                completado=False,
                descripcion=(
                    f"Inicio: distancia[{self.origen}] = 0 km; "
                    f"el resto de los vértices inician en ∞."
                ),
            )
        )

        while cola_prioridad:
            dist_actual, u = heapq.heappop(cola_prioridad)
            if u in visitados:
                continue

            visitados.add(u)
            paso_num += 1

            if u == self.destino:
                ruta_optima = self._reconstruir_ruta(previos)
                self.historial.append(
                    PasoDijkstra(
                        paso=paso_num,
                        nodo_actual=u,
                        arista_evaluada=None,
                        visitados=set(visitados),
                        distancias=dict(distancias),
                        previos=dict(previos),
                        ruta_final=ruta_optima,
                        completado=True,
                        descripcion=(
                            f"¡Destino [{self.destino}] alcanzado! Ruta óptima: "
                            f"{' → '.join(ruta_optima)} ({int(distancias[self.destino])} km)."
                        ),
                    )
                )
                return

            self.historial.append(
                PasoDijkstra(
                    paso=paso_num,
                    nodo_actual=u,
                    arista_evaluada=None,
                    visitados=set(visitados),
                    distancias=dict(distancias),
                    previos=dict(previos),
                    ruta_final=[],
                    completado=False,
                    descripcion=(
                        f"Extrayendo vértice [{u}] de la cola de prioridad "
                        f"(costo acumulado = {int(dist_actual)} km)."
                    ),
                )
            )

            # Explorar vecinos y aplicar relajación de aristas
            for vecino, peso in self.grafo.adyacencia[u]:
                if vecino in visitados:
                    continue

                paso_num += 1
                nueva_dist = dist_actual + peso
                dist_anterior = distancias[vecino]

                if nueva_dist < dist_anterior:
                    distancias[vecino] = nueva_dist
                    previos[vecino] = u
                    heapq.heappush(cola_prioridad, (nueva_dist, vecino))
                    ant_txt = "∞" if dist_anterior == float("inf") else f"{int(dist_anterior)}"
                    desc = (
                        f"Relajación exitosa ({u} → {vecino}, +{peso} km): "
                        f"{int(nueva_dist)} < {ant_txt} → actualizado previo[{vecino}] = {u}."
                    )
                else:
                    desc = (
                        f"Sin mejora ({u} → {vecino}, +{peso} km): "
                        f"{int(nueva_dist)} >= {int(dist_anterior)} km (se conserva ruta previa)."
                    )

                self.historial.append(
                    PasoDijkstra(
                        paso=paso_num,
                        nodo_actual=u,
                        arista_evaluada=(u, vecino),
                        visitados=set(visitados),
                        distancias=dict(distancias),
                        previos=dict(previos),
                        ruta_final=[],
                        completado=False,
                        descripcion=desc,
                    )
                )

        # En caso de grafo desconectado
        self.historial.append(
            PasoDijkstra(
                paso=paso_num + 1,
                nodo_actual=None,
                arista_evaluada=None,
                visitados=set(visitados),
                distancias=dict(distancias),
                previos=dict(previos),
                ruta_final=[],
                completado=True,
                descripcion=f"Exploración finalizada: no existe camino entre {self.origen} y {self.destino}.",
            )
        )


def construir_red_ciudades() -> GrafoPonderado:
    """Crea una red logística de 7 nodos y 11 carreteras ponderadas."""
    g = GrafoPonderado()
    g.agregar_vertice("A", "Almacén Central", 110, 190)
    g.agregar_vertice("B", "Nodo Norte", 270, 75)
    g.agregar_vertice("C", "Hub Sur", 270, 305)
    g.agregar_vertice("D", "Parque Industrial", 450, 190)
    g.agregar_vertice("E", "Puerto Este", 620, 75)
    g.agregar_vertice("F", "Aduana Valle", 620, 305)
    g.agregar_vertice("G", "Terminal Destino", 780, 190)

    aristas = [
        ("A", "B", 12),
        ("A", "C", 8),
        ("B", "C", 5),
        ("B", "D", 14),
        ("B", "E", 25),
        ("C", "D", 9),
        ("C", "F", 18),
        ("D", "E", 10),
        ("D", "F", 7),
        ("E", "G", 11),
        ("F", "G", 9),
    ]
    for u, v, w in aristas:
        g.agregar_arista(u, v, w)

    return g


# =====================================================================
# 2. INTERFAZ GRÁFICA INTERACTIVA (NiceGUI)
# =====================================================================

def construir_interfaz() -> None:
    ui.colors(
        primary="#38bdf8",
        secondary="#818cf8",
        accent="#34d399",
        dark="#0f172a",
        positive="#10b981",
        negative="#ef4444",
        warning="#f59e0b",
    )
    ui.query("body").style("background-color: #0b1120; color: #f8fafc; font-family: 'Inter', sans-serif;")

    grafo = construir_red_ciudades()
    opciones_nodos = {
        cod: f"{cod} — {grafo.nombres_completos[cod]}" for cod in grafo.vertices()
    }

    estado = {
        "origen": "A",
        "destino": "G",
        "motor": MotorDijkstra(grafo, "A", "G"),
        "indice": 0,
        "corriendo": False,
    }

    # --- Encabezado ---
    with ui.header().classes("bg-slate-900 border-b border-slate-800 px-6 py-3 flex items-center justify-between"):
        with ui.row().classes("items-center gap-3"):
            ui.icon("hub", size="30px").classes("text-emerald-400")
            with ui.column().classes("gap-0"):
                ui.label("RutaCorta Dijkstra — Grafo Ponderado").classes("text-lg font-bold text-slate-100")
                ui.label("Estructura No Lineal: Listas de Adyacencia + Cola de Prioridad O((V + E) log V)").classes(
                    "text-xs text-slate-400"
                )
        with ui.row().classes("items-center gap-3"):
            badge_paso = ui.badge("Paso: 0 / 0", color="sky").classes("text-sm px-3 py-1 font-mono")
            badge_costo = ui.badge("Costo destino: ∞", color="emerald").classes("text-sm px-3 py-1 font-mono")

    # --- Contenedor Principal ---
    with ui.column().classes("w-full max-w-7xl mx-auto p-6 gap-5"):

        # Bitácora en vivo
        with ui.card().classes("w-full bg-slate-900/90 border border-emerald-500/30 p-4"):
            with ui.row().classes("items-center gap-3"):
                ui.icon("terminal", size="22px").classes("text-emerald-400")
                lbl_evento = ui.label("").classes("font-mono text-sm text-emerald-200")

        # Barra de Controles y Selectores de Ruta
        with ui.card().classes("w-full bg-slate-900 border border-slate-800 p-4"):
            with ui.row().classes("items-center flex-wrap gap-3 w-full"):
                sel_origen = (
                    ui.select(options=opciones_nodos, value="A", label="Origen")
                    .props("dense outlined dark")
                    .classes("w-52")
                )
                sel_destino = (
                    ui.select(options=opciones_nodos, value="G", label="Destino")
                    .props("dense outlined dark")
                    .classes("w-52")
                )

                btn_play = ui.button("Iniciar Auto", icon="play_arrow", color="positive").props("no-caps")
                btn_prev = ui.button("Anterior", icon="skip_previous", color="secondary").props("outline no-caps")
                btn_next = ui.button("Siguiente", icon="skip_next", color="primary").props("no-caps")
                btn_reset = ui.button("Reiniciar", icon="restart_alt", color="warning").props("outline no-caps")

        # Área Visual: Mapa SVG (8 cols) + Tabla de Distancias (4 cols)
        with ui.grid(columns=12).classes("w-full gap-5"):

            # Lienzo del Grafo Ponderado
            with ui.card().classes("col-span-12 lg:col-span-8 bg-slate-900 border border-slate-800 p-5"):
                with ui.row().classes("items-center justify-between w-full mb-3 flex-wrap gap-2"):
                    ui.label("Red de Vértices y Aristas Ponderadas (km)").classes(
                        "text-base font-bold text-slate-100"
                    )
                    with ui.row().classes("items-center gap-2 text-xs"):
                        ui.html(
                            '<span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 '
                            'border border-amber-500/40">Actual</span>'
                        )
                        ui.html(
                            '<span class="px-2 py-0.5 rounded bg-sky-500/20 text-sky-300 '
                            'border border-sky-500/40">Visitado</span>'
                        )
                        ui.html(
                            '<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 '
                            'border border-emerald-500/40">Ruta Óptima</span>'
                        )

                contenedor_svg = ui.html("").classes("w-full flex justify-center overflow-x-auto")

            # Tabla en vivo de distancias mínimas y predecesores
            with ui.card().classes("col-span-12 lg:col-span-4 bg-slate-900 border border-slate-800 p-5"):
                with ui.row().classes("items-center justify-between w-full mb-2"):
                    ui.label("Tabla de Distancias (Dijkstra)").classes("text-base font-bold text-slate-100")
                    ui.badge("Relaxation", color="indigo").props("dense")

                ui.label("Distancia mínima acumulada desde el origen y vértice previo:").classes(
                    "text-xs text-slate-400 mb-3"
                )
                contenedor_tabla = ui.column().classes("w-full gap-2")

    # --- Generador SVG ---
    def generar_svg(paso: PasoDijkstra) -> str:
        ancho, alto = 880, 385
        partes = [
            f'<svg width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}" '
            'class="bg-slate-950 rounded-lg border border-slate-800">'
        ]

        # Conjunto de pares de aristas pertenecientes a la ruta óptima final
        pares_ruta: Set[Tuple[str, str]] = set()
        if len(paso.ruta_final) > 1:
            for i in range(len(paso.ruta_final) - 1):
                a, b = paso.ruta_final[i], paso.ruta_final[i + 1]
                pares_ruta.add((a, b))
                pares_ruta.add((b, a))

        # 1. Dibujar aristas ponderadas
        for u, v, peso in grafo.aristas_unicas:
            x1, y1 = grafo.coordenadas[u]
            x2, y2 = grafo.coordenadas[v]

            es_ruta = (u, v) in pares_ruta
            es_evaluada = paso.arista_evaluada in [(u, v), (v, u)]
            es_arbol_previo = paso.previos.get(v) == u or paso.previos.get(u) == v

            color_linea = "#334155"
            grosor = "2"
            if es_ruta:
                color_linea = "#10b981"
                grosor = "4.5"
            elif es_evaluada:
                color_linea = "#f59e0b"
                grosor = "3.5"
            elif es_arbol_previo:
                color_linea = "#38bdf8"
                grosor = "2.5"

            partes.append(
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                f'stroke="{color_linea}" stroke-width="{grosor}" />'
            )

            # Etiqueta del peso en el punto medio de la arista
            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2
            partes.append(
                f'<rect x="{mx - 18}" y="{my - 11}" width="36" height="20" rx="5" '
                f'fill="#0f172a" stroke="{color_linea}" stroke-width="1.2" />'
            )
            partes.append(
                f'<text x="{mx}" y="{my + 3}" text-anchor="middle" fill="#e2e8f0" '
                f'font-size="11" font-weight="bold" font-family="monospace">{peso}k</text>'
            )

        # 2. Dibujar vértices
        for cod in grafo.vertices():
            x, y = grafo.coordenadas[cod]
            en_ruta = cod in paso.ruta_final
            es_actual = cod == paso.nodo_actual
            esta_visitado = cod in paso.visitados

            relleno = "#0f172a"
            borde = "#64748b"
            if en_ruta:
                relleno = "#064e3b"
                borde = "#10b981"
            elif es_actual:
                relleno = "#78350f"
                borde = "#f59e0b"
            elif esta_visitado:
                relleno = "#0c4a6e"
                borde = "#38bdf8"

            partes.append(
                f'<circle cx="{x}" cy="{y}" r="24" fill="{relleno}" stroke="{borde}" stroke-width="3" />'
            )
            partes.append(
                f'<text x="{x}" y="{y + 5}" text-anchor="middle" fill="#f8fafc" '
                f'font-size="14" font-weight="bold" font-family="monospace">{cod}</text>'
            )

            # Etiqueta superior con distancia acumulada
            d_val = paso.distancias[cod]
            d_txt = "∞" if d_val == float("inf") else f"{int(d_val)} km"
            partes.append(
                f'<text x="{x}" y="{y - 31}" text-anchor="middle" fill="#38bdf8" '
                f'font-size="11" font-weight="bold" font-family="monospace">{d_txt}</text>'
            )
            # Nombre de la ubicación debajo del nodo
            partes.append(
                f'<text x="{x}" y="{y + 39}" text-anchor="middle" fill="#94a3b8" '
                f'font-size="10" font-family="sans-serif">{grafo.nombres_completos[cod]}</text>'
            )

        partes.append("</svg>")
        return "".join(partes)

    # --- Renderizado General ---
    def refrescar_vista() -> None:
        motor: MotorDijkstra = estado["motor"]
        idx: int = estado["indice"]
        paso: PasoDijkstra = motor.historial[idx]
        total_pasos = len(motor.historial) - 1

        badge_paso.set_text(f"Paso: {idx} / {total_pasos}")
        dist_dest = paso.distancias[estado["destino"]]
        costo_txt = "∞" if dist_dest == float("inf") else f"{int(dist_dest)} km"
        badge_costo.set_text(f"Costo a {estado['destino']}: {costo_txt}")
        lbl_evento.set_text(paso.descripcion)

        contenedor_svg.content = generar_svg(paso)

        # Actualizar tabla lateral de distancias
        contenedor_tabla.clear()
        with contenedor_tabla:
            for cod in grafo.vertices():
                d_val = paso.distancias[cod]
                d_str = "∞" if d_val == float("inf") else f"{int(d_val)} km"
                prev_str = paso.previos[cod] or "—"

                en_ruta = cod in paso.ruta_final
                es_actual = cod == paso.nodo_actual
                visitado = cod in paso.visitados

                if en_ruta:
                    estilo = "bg-emerald-950/40 border-emerald-500/50 text-emerald-200"
                    estado_tag = "RUTA ÓPTIMA"
                elif es_actual:
                    estilo = "bg-amber-950/40 border-amber-500/50 text-amber-200"
                    estado_tag = "EVALUANDO"
                elif visitado:
                    estilo = "bg-sky-950/30 border-sky-500/40 text-sky-200"
                    estado_tag = "VISITADO"
                else:
                    estilo = "bg-slate-950 border-slate-800 text-slate-400"
                    estado_tag = "PENDIENTE"

                with ui.row().classes(
                    f"w-full items-center justify-between border {estilo} px-3 py-2 rounded text-xs font-mono"
                ):
                    with ui.column().classes("gap-0"):
                        ui.label(f"[{cod}] {grafo.nombres_completos[cod]}").classes("font-bold")
                        ui.label(f"Previo: {prev_str} • {estado_tag}").classes("text-[10px] opacity-80")
                    ui.label(d_str).classes("text-sm font-bold")

    # --- Timer y Controladores ---
    def tick_auto() -> None:
        if not estado["corriendo"]:
            return
        motor: MotorDijkstra = estado["motor"]
        if estado["indice"] < len(motor.historial) - 1:
            estado["indice"] += 1
            refrescar_vista()
        else:
            estado["corriendo"] = False
            btn_play.set_text("Iniciar Auto")
            btn_play.props("icon=play_arrow color=positive")

    ui.timer(0.85, tick_auto)

    def recalcular_ruta() -> None:
        estado["corriendo"] = False
        btn_play.set_text("Iniciar Auto")
        btn_play.props("icon=play_arrow color=positive")
        origen = str(sel_origen.value or "A")
        destino = str(sel_destino.value or "G")
        estado["origen"] = origen
        estado["destino"] = destino
        estado["motor"] = MotorDijkstra(grafo, origen, destino)
        estado["indice"] = 0
        refrescar_vista()

    def toggle_play() -> None:
        motor: MotorDijkstra = estado["motor"]
        if estado["indice"] >= len(motor.historial) - 1:
            estado["indice"] = 0
        estado["corriendo"] = not estado["corriendo"]
        if estado["corriendo"]:
            btn_play.set_text("Pausar")
            btn_play.props("icon=pause color=warning")
        else:
            btn_play.set_text("Iniciar Auto")
            btn_play.props("icon=play_arrow color=positive")

    def paso_siguiente() -> None:
        estado["corriendo"] = False
        btn_play.set_text("Iniciar Auto")
        btn_play.props("icon=play_arrow color=positive")
        motor: MotorDijkstra = estado["motor"]
        if estado["indice"] < len(motor.historial) - 1:
            estado["indice"] += 1
            refrescar_vista()

    def paso_anterior() -> None:
        estado["corriendo"] = False
        btn_play.set_text("Iniciar Auto")
        btn_play.props("icon=play_arrow color=positive")
        if estado["indice"] > 0:
            estado["indice"] -= 1
            refrescar_vista()

    def reiniciar() -> None:
        estado["corriendo"] = False
        btn_play.set_text("Iniciar Auto")
        btn_play.props("icon=play_arrow color=positive")
        estado["indice"] = 0
        refrescar_vista()

    sel_origen.on_value_change(lambda _: recalcular_ruta())
    sel_destino.on_value_change(lambda _: recalcular_ruta())
    btn_play.on_click(toggle_play)
    btn_next.on_click(paso_siguiente)
    btn_prev.on_click(paso_anterior)
    btn_reset.on_click(reiniciar)

    refrescar_vista()


construir_interfaz()
ui.run(title="RutaCorta Dijkstra | Estructuras No Lineales", port=8080, reload=False)