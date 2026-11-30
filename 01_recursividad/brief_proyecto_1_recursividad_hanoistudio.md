# Proyecto 1: HanoiStudio — Torres de Hanói y Pila de Llamadas 🗼📚

## Ubicación del Proyecto
- **Carpeta:** `C:\EstructDat\EstructurasLab\01_recursividad\`
- **Archivos:**
  - `BRIEF_1_RECURSIVIDAD.md` (este documento de especificaciones).
  - `main.py` (aplicación principal en Python + NiceGUI).

## Objetivo
Crear una aplicación educativa en Python que visualice uno de los problemas clásicos de la **recursividad** y la estrategia **Divide y Vencerás**: las **Torres de Hanói**, acompañadas de una inspección en tiempo real de la **Pila de Llamadas (*Call Stack*)**.

El problema consiste en trasladar una pila de $n$ discos de distintos tamaños desde la **Torre A (Origen)** hasta la **Torre C (Destino)** utilizando la **Torre B (Auxiliar)**, respetando dos reglas estrictas:
1. Solo se puede mover **un disco** a la vez (el que está en la cima de una torre).
2. Nunca se puede colocar un disco **más grande** encima de uno **más pequeño**.

---

## Tecnología
- Python 3.10 o superior (ejecutado desde el entorno virtual `C:\EstructDat\.venv`).
- **NiceGUI** para la interfaz web interactiva (se abre en `http://127.0.0.1:8080`).
- Grabación previa de fotogramas (`historial`) y reproducción paso a paso mediante `ui.timer`.
- Sin dependencias externas complejas (únicamente `nicegui` y bibliotecas estándar).
- Código organizado y comentado en español.

---

## Diseño visual
- Tema oscuro de laboratorio técnico en tonos pizarra (`slate`), cielo (`sky`), esmeralda (`emerald`) y ámbar (`amber`).
- Título: **HanoiStudio — Recursividad y Pila de Llamadas**.
- Cabecera con indicadores en vivo del número de movimiento actual (`Movimiento: X / 2^n - 1`) y la profundidad actual de la pila (`Profundidad Pila`).
- **Barra de Control:**
  - Botones de reproducción: **Iniciar Auto / Pausar**, **Anterior (`⏮`)**, **Siguiente (`⏭`)** y **Reiniciar**.
  - Selector de cantidad de discos ($n \in \{2, 3, 4, 5\}$) mostrando dinámicamente la fórmula $2^n - 1$.
- **Área Principal dividida en 2 columnas:**
  - **Escenario de Torres (A → C):** Tres tarjetas verticales con poste central y discos proporcionales coloreados que destacan en ámbar la torre origen y en esmeralda la torre destino en cada movimiento.
  - **Monitor de *Call Stack* (LIFO):** Muestra cada llamada activa `hanoi(n, origen -> destino, aux)` apilada de arriba hacia abajo, resaltando el marco superior (`TOP`) cuando alcanza el **Caso Base ($n = 1$)**.

---

## Algoritmo: mantenerlo básico
La lógica recursiva debe separarse por completo de la interfaz gráfica y mantenerse legible para estudiantes:

```python
def hanoi(n, origen, destino, auxiliar):
    # Caso Base: un solo disco se mueve directamente
    if n == 1:
        mover_disco(origen, destino)
        return

    # Paso Recursivo 1: mover n - 1 discos al poste auxiliar
    hanoi(n - 1, origen, auxiliar, destino)

    # Mover el disco base n hacia el destino
    mover_disco(origen, destino)

    # Paso Recursivo 2: mover los n - 1 discos desde auxiliar hacia destino
    hanoi(n - 1, auxiliar, destino, origen)
```

---

## Requisitos de código
- Mantener todo el código ejecutable en un único archivo `main.py` autocontenido dentro de `EstructurasLab\01_recursividad`.
- Separar la lógica en `MotorHanoiRecursivo` (sin código de pantalla) y la vista en `construir_interfaz` (NiceGUI).
- Comentar en español el **Caso Base**, los **dos pasos recursivos** y el manejo de estados discretos.

---

## Instrucciones para el Agente de IA (freebuff)

> **Copia y entrega este bloque a tu agente de IA dentro de la carpeta `EstructurasLab\01_recursividad`:**
>
> "Actúa como un desarrollador senior de Python e instructor de estructuras de datos. Lee el archivo `BRIEF_1_RECURSIVIDAD.md` en esta carpeta (`01_recursividad`) y construye la aplicación completa en **Python** y **NiceGUI**.
>
> Reglas obligatorias:
> 1. Implementa la clase `MotorHanoiRecursivo` que resuelva las Torres de Hanói recursivamente para $n \in [2, 5]$ discos, guardando en cada movimiento una instantánea del estado de las torres y el contenido exacto de la pila de llamadas activas (`FrameLlamada`).
> 2. En la interfaz con NiceGUI, dibuja las 3 torres (`A`, `B`, `C`) con sus discos apilados proporcionalmente y, al costado, el monitor en vivo del *Call Stack* señalando el marco `TOP` y los casos base ($n = 1$).
> 3. Incluye controles para reproducción automática (`ui.timer`), avanzar, retroceder, reiniciar y cambiar la cantidad de discos."