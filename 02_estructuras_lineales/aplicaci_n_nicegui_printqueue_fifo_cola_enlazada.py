"""
PrintQueue FIFO — Cola Enlazada de Impresión (Python + NiceGUI)
================================================================
Proyecto 2 de EstructurasLab (Carpeta: EstructurasLab/02_estructuras_lineales/main.py)
Implementación pura de una Cola Simple (Queue — FIFO: First In, First Out)
mediante nodos enlazados dinámicos con punteros `frente` y `final` en O(1).

Estructura del archivo:
1. Lógica pura (`NodoDocumento`, `ColaImpresion`, `MotorImpresora`): gestiona
   los enlaces `siguiente`, `enqueue` al final y `dequeue` desde el frente.
2. Interfaz gráfica (`construir_interfaz`): visualización en vivo de la cola,
   punteros `FRENTE` y `FINAL`, progreso de impresión y controles con `ui.timer`.

Ejecución desde C:\\EstructDat (con .venv activo):
    python EstructurasLab/02_estructuras_lineales/main.py
"""

from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from nicegui import ui


# =====================================================================
# 1. CAPA DE ESTRUCTURA DE DATOS (Lógica pura - Cola Enlazada FIFO)
# =====================================================================

@dataclass
class NodoDocumento:
    """Nodo enlazado que representa un trabajo pendiente en la cola de impresión."""
    doc_id: str
    nombre: str
    paginas_totales: int
    paginas_restantes: int
    color: str
    siguiente: Optional["NodoDocumento"] = None


class ColaImpresion:
    """Cola Simple (FIFO) implementada con punteros `frente` y `final` en O(1)."""

    def __init__(self) -> None:
        self.frente: Optional[NodoDocumento] = None
        self.final: Optional[NodoDocumento] = None
        self.tamano: int = 0

    def esta_vacia(self) -> bool:
        return self.frente is None

    def enqueue(self, doc_id: str, nombre: str, paginas: int, color: str) -> NodoDocumento:
        """Inserta un nodo al FINAL de la cola en tiempo constante O(1)."""
        nuevo = NodoDocumento(
            doc_id=doc_id,
            nombre=nombre,
            paginas_totales=paginas,
            paginas_restantes=paginas,
            color=color,
            siguiente=None,
        )
        if self.esta_vacia():
            # Si la cola estaba vacía, ambos punteros apuntan al único nodo
            self.frente = nuevo
            self.final = nuevo
        else:
            assert self.final is not None
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1
        return nuevo

    def dequeue(self) -> Optional[NodoDocumento]:
        """Extrae y devuelve el nodo ubicado en el FRENTE de la cola en O(1)."""
        if self.esta_vacia() or self.frente is None:
            return None

        atendido = self.frente
        self.frente = self.frente.siguiente

        # Caso borde: si el frente quedó en None, la cola se vació por completo
        if self.frente is None:
            self.final = None

        atendido.siguiente = None
        self.tamano -= 1
        return atendido

    def serializar_nodos(self) -> List[Dict[str, Any]]:
        """Recorre los punteros desde `frente` hasta `final` solo para mostrar en pantalla."""
        resultado: List[Dict[str, Any]] = []
        cursor = self.frente
        while cursor is not None:
            sig_id = cursor.siguiente.doc_id if cursor.siguiente is not None else "None"
            resultado.append({
                "doc_id": cursor.doc_id,
                "nombre": cursor.nombre,
                "paginas_totales": cursor.paginas_totales,
                "paginas_restantes": cursor.paginas_restantes,
                "color": cursor.color,
                "siguiente_id": sig_id,
                "es_frente": cursor == self.frente,
                "es_final": cursor == self.final,
            })
            cursor = cursor.siguiente
        return resultado


# =====================================================================
# 2. MOTOR DE SIMULACIÓN DE IMPRESORA (Estados discretos para UI)
# =====================================================================

PALETA_DOCS = [
    "#38bdf8",  # Sky
    "#34d399",  # Emerald
    "#fbbf24",  # Amber
    "#a78bfa",  # Violet
    "#f472b6",  # Pink
    "#fb923c",  # Orange
]


class MotorImpresora:
    def __init__(self) -> None:
        self.cola = ColaImpresion()
        self.contador_docs: int = 1
        self.paginas_impresas_total: int = 0
        self.completados: List[Dict[str, Any]] = []
        self.mensaje_evento: str = "Cola lista. Encola documentos o inicia la impresora."
        self.cargar_escenario_inicial()

    def cargar_escenario_inicial(self) -> None:
        self.cola = ColaImpresion()
        self.contador_docs = 1
        self.paginas_impresas_total = 0
        self.completados = []

        trabajos_base = [
            ("Practica_Recursividad.pdf", 3),
            ("Diagrama_Nodos.png", 2),
            ("Reporte_Laboratorio.docx", 4),
            ("Factura_Equipo.pdf", 2),
        ]
        for nombre, paginas in trabajos_base:
            self.agregar_documento(nombre, paginas, silencioso=True)

        frente_id = self.cola.frente.doc_id if self.cola.frente else "None"
        final_id = self.cola.final.doc_id if self.cola.final else "None"
        self.mensaje_evento = (
            f"Cola inicializada con {self.cola.tamano} trabajos. "
            f"Punteros: frente -> {frente_id} | final -> {final_id}."
        )

    def agregar_documento(self, nombre: str, paginas: int, silencioso: bool = False) -> None:
        doc_id = f"D{self.contador_docs:02d}"
        color = PALETA_DOCS[(self.contador_docs - 1) % len(PALETA_DOCS)]
        self.contador_docs += 1
        nombre_limpio = nombre.strip() or f"Documento_{doc_id}.pdf"
        nodo = self.cola.enqueue(doc_id, nombre_limpio, max(1, min(15, paginas)), color)
        if not silencioso:
            self.mensaje_evento = (
                f"ENQUEUE O(1): [{nodo.doc_id}] '{nodo.nombre}' ({nodo.paginas_totales} págs) "
                f"enlazado al final. Puntero final -> {nodo.doc_id}."
            )

    def procesar_paso_impresion(self) -> bool:
        """Imprime 1 página del documento en `frente`. Ejecuta `dequeue()` al terminar."""
        if self.cola.esta_vacia() or self.cola.frente is None:
            self.mensaje_evento = "Cola vacía (frente = None, final = None). No hay trabajos pendientes."
            return False

        actual = self.cola.frente
        actual.paginas_restantes -= 1
        self.paginas_impresas_total += 1

        if actual.paginas_restantes <= 0:
            terminado = self.cola.dequeue()
            assert terminado is not None
            self.completados.append({
                "doc_id": terminado.doc_id,
                "nombre": terminado.nombre,
                "paginas": terminado.paginas_totales,
            })
            nuevo_frente = self.cola.frente.doc_id if self.cola.frente else "None"
            self.mensaje_evento = (
                f"DEQUEUE O(1): [{terminado.doc_id}] '{terminado.nombre}' completado y extraído del frente. "
                f"Nuevo puntero frente -> {nuevo_frente}."
            )
        else:
            self.mensaje_evento = (
                f"Imprimiendo [{actual.doc_id}] '{actual.nombre}': "
                f"restan {actual.paginas_restantes}/{actual.paginas_totales} páginas en el frente."
            )
        return True


# =====================================================================
# 3. INTERFAZ GRÁFICA INTERACTIVA (NiceGUI)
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

    motor = MotorImpresora()
    estado_ui = {"imprimiendo": False}

    # --- Encabezado ---
    with ui.header().classes("bg-slate-900 border-b border-slate-800 px-6 py-3 flex items-center justify-between"):
        with ui.row().classes("items-center gap-3"):
            ui.icon("print", size="30px").classes("text-sky-400")
            with ui.column().classes("gap-0"):
                ui.label("PrintQueue FIFO — Cola Enlazada de Impresión").classes("text-lg font-bold text-slate-100")
                ui.label("Estructura Lineal: First In, First Out (enqueue en final / dequeue en frente)").classes(
                    "text-xs text-slate-400"
                )
        with ui.row().classes("items-center gap-3"):
            badge_cola = ui.badge("En cola: 4", color="sky").classes("text-sm px-3 py-1 font-mono")
            badge_paginas = ui.badge("Páginas impresas: 0", color="emerald").classes("text-sm px-3 py-1 font-mono")

    # --- Contenedor Principal ---
    with ui.column().classes("w-full max-w-7xl mx-auto p-6 gap-5"):

        # Bitácora en vivo
        with ui.card().classes("w-full bg-slate-900/90 border border-sky-500/30 p-4"):
            with ui.row().classes("items-center gap-3"):
                ui.icon("terminal", size="22px").classes("text-sky-400")
                lbl_evento = ui.label(motor.mensaje_evento).classes("font-mono text-sm text-sky-200")

        # Panel de Control e Inserción
        with ui.grid(columns=12).classes("w-full gap-4"):
            # Control de la impresora (6 columnas)
            with ui.card().classes("col-span-12 lg:col-span-6 bg-slate-900 border border-slate-800 p-4"):
                ui.label("Control del Servidor de Impresión").classes("text-sm font-semibold text-slate-300 mb-2")
                with ui.row().classes("items-center flex-wrap gap-3"):
                    btn_play = ui.button("Iniciar Impresora", icon="play_arrow", color="positive").props("no-caps")
                    btn_paso = ui.button("Imprimir 1 Página", icon="skip_next", color="primary").props("no-caps")
                    btn_reset = ui.button("Reiniciar Cola", icon="restart_alt", color="warning").props(
                        "outline no-caps"
                    )

            # Encolar nuevo documento (6 columnas)
            with ui.card().classes("col-span-12 lg:col-span-6 bg-slate-900 border border-slate-800 p-4"):
                ui.label("Encolar Nuevo Documento (enqueue al final)").classes(
                    "text-sm font-semibold text-slate-300 mb-2"
                )
                with ui.row().classes("items-center gap-2 w-full no-wrap"):
                    inp_nombre = (
                        ui.input(placeholder="Ej. Proyecto_Final.pdf")
                        .props("dense outlined dark")
                        .classes("flex-1")
                    )
                    inp_paginas = (
                        ui.number(label="Págs", value=3, min=1, max=10, step=1)
                        .props("dense outlined dark")
                        .classes("w-24")
                    )
                    btn_encolar = ui.button("Encolar", icon="add_circle", color="secondary").props("no-caps")

        # Visualización de Nodos Enlazados en Memoria
        with ui.card().classes("w-full bg-slate-900 border border-slate-800 p-5"):
            with ui.row().classes("items-center justify-between w-full mb-3"):
                ui.label("Memoria Dinámica — Fila de Nodos Enlazados (FIFO)").classes(
                    "text-base font-bold text-slate-100"
                )
                with ui.row().classes("items-center gap-3 text-xs"):
                    ui.html('<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">FRENTE (Sale primero)</span>')
                    ui.html('<span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/40">FINAL (Entra último)</span>')

            contenedor_fila = ui.column().classes("w-full items-center gap-3 py-2")

        # Panel inferior: Tabla de Punteros y Documentos Completados
        with ui.grid(columns=12).classes("w-full gap-4"):
            with ui.card().classes("col-span-12 md:col-span-7 bg-slate-900 border border-slate-800 p-4"):
                ui.label("Inspección de Punteros (siguiente)").classes(
                    "text-sm font-semibold text-slate-300 mb-2"
                )
                tabla_punteros = ui.column().classes("w-full gap-1")

            with ui.card().classes("col-span-12 md:col-span-5 bg-slate-900 border border-slate-800 p-4"):
                ui.label("Bandeja de Salida (Documentos Impresos)").classes(
                    "text-sm font-semibold text-slate-300 mb-2"
                )
                lista_completados = ui.column().classes("w-full gap-2")

    # --- Renderizado ---
    def refrescar_vista() -> None:
        nodos = motor.cola.serializar_nodos()
        badge_cola.set_text(f"En cola: {motor.cola.tamano}")
        badge_paginas.set_text(f"Páginas impresas: {motor.paginas_impresas_total}")
        lbl_evento.set_text(motor.mensaje_evento)

        # 1. Tarjetas horizontales de la cola
        contenedor_fila.clear()
        with contenedor_fila:
            if not nodos:
                with ui.column().classes("items-center py-8 text-slate-500"):
                    ui.icon("inbox", size="44px").classes("text-slate-600")
                    ui.label("Cola vacía: frente = None y final = None.").classes("text-sm font-mono")
            else:
                with ui.row().classes("items-center justify-center flex-wrap gap-3 w-full"):
                    for idx, n in enumerate(nodos):
                        borde = "border-emerald-400 border-2 shadow-lg shadow-emerald-500/15" if n["es_frente"] else "border-slate-700"
                        with ui.card().classes(f"bg-slate-950 {borde} p-3 w-52 transition-all"):
                            with ui.row().classes("items-center justify-between w-full"):
                                ui.label(n["doc_id"]).classes("font-mono font-bold text-base").style(
                                    f"color: {n['color']}"
                                )
                                with ui.row().classes("gap-1"):
                                    if n["es_frente"]:
                                        ui.badge("FRENTE", color="positive").props("dense")
                                    if n["es_final"]:
                                        ui.badge("FINAL", color="warning").props("dense")

                            ui.label(n["nombre"]).classes("text-sm font-semibold text-slate-200 truncate mt-1")

                            progreso = max(0.0, n["paginas_restantes"] / n["paginas_totales"])
                            ui.linear_progress(value=progreso, show_value=False).props(
                                "rounded size=8px color=primary"
                            ).classes("my-2")

                            with ui.row().classes("items-center justify-between w-full text-xs text-slate-400 font-mono"):
                                ui.label(f"Restan: {n['paginas_restantes']}/{n['paginas_totales']}p")
                                ui.label(f"sig->{n['siguiente_id']}").classes("text-sky-400")

                            if n["es_frente"]:
                                ui.label("▶ EN IMPRESORA").classes(
                                    "text-[11px] font-bold text-emerald-300 bg-emerald-500/15 px-2 py-0.5 rounded mt-2 text-center w-full"
                                )

                        if idx < len(nodos) - 1:
                            ui.icon("east", size="24px").classes("text-slate-500")

        # 2. Tabla de punteros
        tabla_punteros.clear()
        with tabla_punteros:
            if not nodos:
                ui.label("frente -> None | final -> None").classes("text-xs text-slate-500 font-mono")
            else:
                for n in nodos:
                    etiquetas = []
                    if n["es_frente"]:
                        etiquetas.append("FRENTE")
                    if n["es_final"]:
                        etiquetas.append("FINAL")
                    rol = " | ".join(etiquetas) if etiquetas else "En espera"
                    with ui.row().classes(
                        "w-full items-center justify-between bg-slate-950/70 px-3 py-1.5 rounded border border-slate-800 text-xs font-mono"
                    ):
                        ui.label(f"[{n['doc_id']}] {n['nombre']}").classes("text-slate-200")
                        ui.label(f"siguiente -> [{n['siguiente_id']}]").classes("text-sky-400")
                        ui.label(rol).classes("text-slate-400")

        # 3. Lista de completados
        lista_completados.clear()
        with lista_completados:
            if not motor.completados:
                ui.label("Aún no ha salido ningún documento de la impresora.").classes("text-xs text-slate-500 italic")
            else:
                for item in reversed(motor.completados):
                    with ui.row().classes(
                        "w-full items-center justify-between bg-emerald-950/30 border border-emerald-500/30 px-3 py-1.5 rounded text-xs"
                    ):
                        ui.label(f"✓ {item['doc_id']} — {item['nombre']}").classes("font-semibold text-emerald-300")
                        ui.label(f"{item['paginas']} págs").classes("font-mono text-emerald-400")

    # --- Timer y Controladores ---
    def tick_impresora() -> None:
        if not estado_ui["imprimiendo"]:
            return
        activo = motor.procesar_paso_impresion()
        refrescar_vista()
        if not activo:
            estado_ui["imprimiendo"] = False
            btn_play.set_text("Iniciar Impresora")
            btn_play.props("icon=play_arrow color=positive")

    ui.timer(0.95, tick_impresora)

    def alternar_play() -> None:
        estado_ui["imprimiendo"] = not estado_ui["imprimiendo"]
        if estado_ui["imprimiendo"]:
            btn_play.set_text("Pausar")
            btn_play.props("icon=pause color=warning")
        else:
            btn_play.set_text("Iniciar Impresora")
            btn_play.props("icon=play_arrow color=positive")

    def ejecutar_un_paso() -> None:
        estado_ui["imprimiendo"] = False
        btn_play.set_text("Iniciar Impresora")
        btn_play.props("icon=play_arrow color=positive")
        motor.procesar_paso_impresion()
        refrescar_vista()

    def reiniciar_cola() -> None:
        estado_ui["imprimiendo"] = False
        btn_play.set_text("Iniciar Impresora")
        btn_play.props("icon=play_arrow color=positive")
        motor.cargar_escenario_inicial()
        refrescar_vista()

    def manejar_encolar() -> None:
        nombre = str(inp_nombre.value or "").strip()
        if not nombre:
            nombre = f"Archivo_{motor.contador_docs}.pdf"
        paginas = int(inp_paginas.value or 3)
        motor.agregar_documento(nombre, paginas)
        inp_nombre.value = ""
        refrescar_vista()

    btn_play.on_click(alternar_play)
    btn_paso.on_click(ejecutar_un_paso)
    btn_reset.on_click(reiniciar_cola)
    btn_encolar.on_click(manejar_encolar)

    refrescar_vista()


construir_interfaz()
ui.run(title="PrintQueue FIFO | Cola Enlazada", port=8080, reload=False)