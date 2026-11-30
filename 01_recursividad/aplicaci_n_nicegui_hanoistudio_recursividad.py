from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from nicegui import ui


# =====================================================================
# 1. CAPA DE ESTRUCTURA DE DATOS Y LÓGICA PURA (Recursividad - Hanói)
# =====================================================================

@dataclass
class FrameLlamada:
    """Representa un marco activo dentro de la pila de llamadas recursivas."""
    nivel: int
    n: int
    origen: str
    destino: str
    auxiliar: str
    fase: str


@dataclass
class PasoHanoi:
    """Instantánea discreta de un estado durante la ejecución recursiva."""
    paso: int
    torres: Dict[str, List[int]]
    pila_llamadas: List[Dict[str, Any]]
    disco_movido: Optional[int]
    desde: Optional[str]
    hacia: Optional[str]
    es_caso_base: bool
    descripcion: str


class MotorHanoiRecursivo:
    """Resuelve las Torres de Hanói recursivamente y captura cada estado."""

    def __init__(self, num_discos: int = 3) -> None:
        self.num_discos = max(2, min(6, num_discos))
        self.torres: Dict[str, List[int]] = {
            "A": list(range(self.num_discos, 0, -1)),
            "B": [],
            "C": [],
        }
        self.pila_activa: List[FrameLlamada] = []
        self.historial: List[PasoHanoi] = []
        self._generar_pasos()

    def _clonar_torres(self) -> Dict[str, List[int]]:
        return {k: list(v) for k, v in self.torres.items()}

    def _clonar_pila(self) -> List[Dict[str, Any]]:
        return [
            {
                "nivel": f.nivel,
                "firma": f"hanoi(n={f.n}, {f.origen} -> {f.destino}, aux={f.auxiliar})",
                "n": f.n,
                "fase": f.fase,
                "es_base": f.n == 1,
            }
            for f in self.pila_activa
        ]

    def _generar_pasos(self) -> None:
        total_teorico = 2**self.num_discos - 1
        self.historial = [
            PasoHanoi(
                paso=0,
                torres=self._clonar_torres(),
                pila_llamadas=[],
                disco_movido=None,
                desde=None,
                hacia=None,
                es_caso_base=False,
                descripcion=(
                    f"Estado inicial: {self.num_discos} discos en Torre A. "
                    f"Movimientos mínimos teóricos: 2^{self.num_discos} - 1 = {total_teorico}."
                ),
            )
        ]

        contador_movimientos = 0

        def _resolver(n: int, origen: str, destino: str, auxiliar: str, nivel: int) -> None:
            nonlocal contador_movimientos
            frame = FrameLlamada(
                nivel=nivel,
                n=n,
                origen=origen,
                destino=destino,
                auxiliar=auxiliar,
                fase="INICIO",
            )
            self.pila_activa.append(frame)

            if n == 1:
                frame.fase = "Caso base alcanzado: mover disco 1 directamente"
                disco = self.torres[origen].pop()
                self.torres[destino].append(disco)
                contador_movimientos += 1
                self.historial.append(
                    PasoHanoi(
                        paso=contador_movimientos,
                        torres=self._clonar_torres(),
                        pila_llamadas=self._clonar_pila(),
                        disco_movido=disco,
                        desde=origen,
                        hacia=destino,
                        es_caso_base=True,
                        descripcion=(
                            f"Mov #{contador_movimientos} [CASO BASE n=1]: "
                            f"Disco {disco} de Torre {origen} -> Torre {destino}."
                        ),
                    )
                )
                self.pila_activa.pop()
                return

            frame.fase = f"Subproblema 1: mover {n - 1} disco(s) {origen} -> {auxiliar}"
            _resolver(n - 1, origen, auxiliar, destino, nivel + 1)

            frame.fase = f"Mover disco {n}: {origen} -> {destino}"
            disco = self.torres[origen].pop()
            self.torres[destino].append(disco)
            contador_movimientos += 1
            self.historial.append(
                PasoHanoi(
                    paso=contador_movimientos,
                    torres=self._clonar_torres(),
                    pila_llamadas=self._clonar_pila(),
                    disco_movido=disco,
                    desde=origen,
                    hacia=destino,
                    es_caso_base=False,
                    descripcion=(
                        f"Mov #{contador_movimientos} [RETORNO n={n}]: "
                        f"Disco {disco} de Torre {origen} -> Torre {destino}."
                    ),
                )
            )

            frame.fase = f"Subproblema 2: mover {n - 1} disco(s) {auxiliar} -> {destino}"
            _resolver(n - 1, auxiliar, destino, origen, nivel + 1)

            self.pila_activa.pop()

        _resolver(self.num_discos, "A", "C", "B", 1)

        # Estado final tras desapilar todas las llamadas recursivas
        self.historial.append(
            PasoHanoi(
                paso=contador_movimientos,
                torres=self._clonar_torres(),
                pila_llamadas=[],
                disco_movido=None,
                desde=None,
                hacia="C",
                es_caso_base=False,
                descripcion=(
                    f"¡Completado en {contador_movimientos} movimientos! "
                    f"Todas las llamadas recursivas retornaron y la pila quedó vacía."
                ),
            )
        )


# =====================================================================
# 2. INTERFAZ GRÁFICA INTERACTIVA (NiceGUI)
# =====================================================================

COLORES_DISCOS = {
    1: "#38bdf8",  # Sky
    2: "#34d399",  # Emerald
    3: "#fbbf24",  # Amber
    4: "#a78bfa",  # Violet
    5: "#f472b6",  # Pink
    6: "#fb923c",  # Orange
}

NOMBRES_TORRES = {
    "A": "TORRE A (Origen)",
    "B": "TORRE B (Auxiliar)",
    "C": "TORRE C (Destino)",
}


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

    estado = {
        "motor": MotorHanoiRecursivo(num_discos=3),
        "indice": 0,
        "corriendo": False,
    }

    with ui.header().classes("bg-slate-900 border-b border-slate-800 px-6 py-3 flex items-center justify-between"):
        with ui.row().classes("items-center gap-3"):
            ui.icon("layers", size="30px").classes("text-sky-400")
            with ui.column().classes("gap-0"):
                ui.label("HanoiStudio — Recursividad y Pila de Llamadas").classes(
                    "text-lg font-bold text-slate-100"
                )
                ui.label("Divide y Vencerás: T(n) = 2T(n - 1) + 1  |  Complejidad O(2^n)").classes(
                    "text-xs text-slate-400"
                )
        with ui.row().classes("items-center gap-3"):
            badge_paso = ui.badge("Movimiento: 0 / 7", color="sky").classes("text-sm px-3 py-1 font-mono")
            badge_pila = ui.badge("Profundidad Pila: 0", color="indigo").classes("text-sm px-3 py-1 font-mono")

    with ui.column().classes("w-full max-w-7xl mx-auto p-6 gap-5"):

        with ui.card().classes("w-full bg-slate-900/90 border border-sky-500/30 p-4"):
            with ui.row().classes("items-center gap-3"):
                ui.icon("terminal", size="22px").classes("text-sky-400")
                lbl_evento = ui.label("").classes("font-mono text-sm text-sky-200")

        with ui.card().classes("w-full bg-slate-900 border border-slate-800 p-4"):
            with ui.row().classes("items-center flex-wrap gap-3 w-full"):
                btn_play = ui.button("Iniciar Auto", icon="play_arrow", color="positive").props("no-caps")
                btn_prev = ui.button("Anterior", icon="skip_previous", color="secondary").props("outline no-caps")
                btn_next = ui.button("Siguiente", icon="skip_next", color="primary").props("no-caps")
                btn_reset = ui.button("Reiniciar", icon="restart_alt", color="warning").props("outline no-caps")

                with ui.row().classes("items-center gap-2 ml-auto"):
                    ui.label("Cantidad de discos (n):").classes("text-xs text-slate-400")
                    sel_discos = ui.toggle([2, 3, 4, 5], value=3).props(
                        "dense unelevated toggle-color=primary color=grey-9 text-color=grey-4"
                    )

        with ui.grid(columns=12).classes("w-full gap-5"):

            with ui.card().classes("col-span-12 lg:col-span-8 bg-slate-900 border border-slate-800 p-5"):
                with ui.row().classes("items-center justify-between w-full mb-3"):
                    ui.label("Escenario de Torres (A → C)").classes("text-base font-bold text-slate-100")
                    lbl_formula = ui.label("Fórmula: 2³ - 1 = 7 movimientos").classes(
                        "text-xs font-mono text-emerald-400"
                    )

                contenedor_torres = ui.grid(columns=3).classes("w-full gap-4 pt-2")

            with ui.card().classes("col-span-12 lg:col-span-4 bg-slate-900 border border-slate-800 p-5"):
                with ui.row().classes("items-center justify-between w-full mb-2"):
                    ui.label("Call Stack (Pila de Llamadas)").classes("text-base font-bold text-slate-100")
                    ui.badge("LIFO", color="amber").props("dense")

                ui.label("El marco superior (TOP) es la llamada recursiva activa en memoria:").classes(
                    "text-xs text-slate-400 mb-3"
                )
                contenedor_pila = ui.column().classes("w-full gap-2")

    def renderizar_html_torre(
        discos: List[int],
        num_discos: int,
        disco_movido: Optional[int],
        es_destino: bool,
    ) -> str:
        """Genera el HTML autocontenido de una torre (poste + discos centrados + base)."""
        discos_html: List[str] = []
        for d in reversed(discos):
            fraccion = (d - 1) / max(1, num_discos - 1)
            ancho_pct = int(38 + fraccion * 54)
            color = COLORES_DISCOS.get(d, "#38bdf8")
            borde_extra = (
                "outline: 2px solid #ffffff; transform: scale(1.03);"
                if (disco_movido == d and es_destino)
                else ""
            )
            discos_html.append(
                f'<div style="'
                f"width: {ancho_pct}%; "
                f"height: 28px; "
                f"line-height: 28px; "
                f"background: {color}; "
                f"color: #090d16; "
                f"font-family: monospace; "
                f"font-weight: 800; "
                f"font-size: 12px; "
                f"text-align: center; "
                f"white-space: nowrap; "
                f"border-radius: 6px; "
                f"box-shadow: 0 2px 6px rgba(0,0,0,0.45); "
                f"z-index: 2; "
                f"transition: all 0.2s ease; "
                f"{borde_extra}"
                f'">Disco {d}</div>'
            )

        apilados = "".join(discos_html)
        return (
            '<div style="width: 100%; display: flex; flex-direction: column; align-items: center;">'
            '  <div style="position: relative; width: 100%; height: 210px; display: flex; '
            'flex-direction: column; justify-content: flex-end; align-items: center; gap: 5px; padding-bottom: 4px;">'
            '    <div style="position: absolute; bottom: 0; left: 50%; transform: translateX(-50%); '
            'width: 8px; height: 192px; background: #475569; border-radius: 4px 4px 0 0; z-index: 1;"></div>'
            f"    {apilados}"
            "  </div>"
            '  <div style="width: 100%; height: 10px; background: #64748b; border-radius: 5px;"></div>'
            "</div>"
        )

    def refrescar_vista() -> None:
        motor: MotorHanoiRecursivo = estado["motor"]
        idx: int = estado["indice"]
        paso_actual: PasoHanoi = motor.historial[idx]
        total_movimientos = 2**motor.num_discos - 1

        badge_paso.set_text(f"Movimiento: {paso_actual.paso} / {total_movimientos}")
        badge_pila.set_text(f"Profundidad Pila: {len(paso_actual.pila_llamadas)}")
        lbl_evento.set_text(paso_actual.descripcion)
        lbl_formula.set_text(f"Fórmula: 2^{motor.num_discos} - 1 = {total_movimientos} movimientos")

        contenedor_torres.clear()
        with contenedor_torres:
            for clave_torre in ["A", "B", "C"]:
                discos = paso_actual.torres[clave_torre]
                es_origen = paso_actual.desde == clave_torre
                es_destino = paso_actual.hacia == clave_torre

                borde_torre = "border-slate-800"
                if es_destino:
                    borde_torre = "border-emerald-500/70"
                elif es_origen:
                    borde_torre = "border-amber-500/60"

                with ui.card().classes(
                    f"bg-slate-950 {borde_torre} border p-4 flex flex-col items-center justify-between gap-3"
                ):
                    ui.label(NOMBRES_TORRES[clave_torre]).classes(
                        "text-xs font-bold tracking-wide text-slate-200 text-center w-full"
                    )
                    html_torre = renderizar_html_torre(
                        discos=discos,
                        num_discos=motor.num_discos,
                        disco_movido=paso_actual.disco_movido,
                        es_destino=es_destino,
                    )
                    ui.html(html_torre).classes("w-full")

        contenedor_pila.clear()
        with contenedor_pila:
            if not paso_actual.pila_llamadas:
                with ui.column().classes("items-center py-8 text-slate-500 w-full"):
                    ui.icon("check_circle_outline", size="36px").classes("text-emerald-500/60")
                    ui.label(
                        "Pila de llamadas vacía (sin marcos pendientes)."
                    ).classes("text-xs text-center")
            else:
                for pos, frame in enumerate(reversed(paso_actual.pila_llamadas)):
                    es_tope = pos == 0
                    if es_tope and frame["es_base"]:
                        estilo = "bg-emerald-950/60 border-emerald-400 text-emerald-200"
                        etiqueta = "TOP • CASO BASE (n=1)"
                    elif es_tope:
                        estilo = "bg-sky-950/70 border-sky-400 text-sky-100"
                        etiqueta = f"TOP • NIVEL {frame['nivel']}"
                    else:
                        estilo = "bg-slate-950 border-slate-800 text-slate-400"
                        etiqueta = f"EN ESPERA • NIVEL {frame['nivel']}"

                    with ui.card().classes(f"w-full border {estilo} p-2.5 gap-1"):
                        ui.label(etiqueta).classes("text-[10px] font-bold tracking-wider uppercase")
                        ui.label(frame["firma"]).classes("font-mono text-xs font-semibold")
                        ui.label(frame["fase"]).classes("text-[11px] opacity-85")

    def tick_auto() -> None:
        if not estado["corriendo"]:
            return
        motor: MotorHanoiRecursivo = estado["motor"]
        if estado["indice"] < len(motor.historial) - 1:
            estado["indice"] += 1
            refrescar_vista()
        else:
            estado["corriendo"] = False
            btn_play.set_text("Iniciar Auto")
            btn_play.props("icon=play_arrow color=positive")

    ui.timer(0.85, tick_auto)

    def toggle_play() -> None:
        motor: MotorHanoiRecursivo = estado["motor"]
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
        motor: MotorHanoiRecursivo = estado["motor"]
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

    def cambiar_discos(e: Any) -> None:
        estado["corriendo"] = False
        btn_play.set_text("Iniciar Auto")
        btn_play.props("icon=play_arrow color=positive")
        estado["motor"] = MotorHanoiRecursivo(num_discos=int(e.value))
        estado["indice"] = 0
        refrescar_vista()

    btn_play.on_click(toggle_play)
    btn_next.on_click(paso_siguiente)
    btn_prev.on_click(paso_anterior)
    btn_reset.on_click(reiniciar)
    sel_discos.on_value_change(cambiar_discos)

    refrescar_vista()


construir_interfaz()
ui.run(title="HanoiStudio | Recursividad", port=8080, reload=False)