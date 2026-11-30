# Proyecto 2: PrintQueue FIFO — Cola Enlazada de Impresión 🖨️📄

## Ubicación del Proyecto
- **Carpeta:** `C:\EstructDat\EstructurasLab\02_estructuras_lineales\`
- **Archivos:**
  - `BRIEF_2_LINEALES.md` (este documento de especificaciones).
  - `main.py` (aplicación principal en Python + NiceGUI).

## Objetivo
Crear una aplicación educativa en Python que visualice una de las **Estructuras de Datos Lineales** más utilizadas en sistemas operativos y redes: la **Cola Enlazada Simple (*Queue* — FIFO: *First In, First Out*)**, aplicada a un servidor de cola de impresión (**PrintQueue FIFO**).

A diferencia de una pila (LIFO), en una **Cola FIFO** el primer documento que entra a la fila es siempre el primero en ser atendido. Al implementarla con **nodos enlazados dinámicos** y mantener dos punteros explícitos (`frente` y `final`), tanto la inserción (`enqueue`) como la extracción (`dequeue`) se realizan en tiempo constante **$O(1)$** sin necesidad de desplazar elementos en memoria.

---

## Tecnología
- Python 3.10 o superior (ejecutado desde el entorno virtual `C:\EstructDat\.venv`).
- **NiceGUI** para la interfaz web interactiva (se abre en `http://127.0.0.1:8080`).
- Procesamiento automático no bloqueante de páginas mediante `ui.timer`.
- Sin librerías externas complejas (únicamente `nicegui` y bibliotecas estándar).
- Código organizado y comentado en español.

---

## Diseño visual
- Tema oscuro técnico en tonos pizarra (`slate`), cielo (`sky`), esmeralda (`emerald`), ámbar (`amber`) e índigo (`indigo`).
- Título: **PrintQueue FIFO — Cola Enlazada de Impresión**.
- Cabecera con indicadores en tiempo real de trabajos en cola (`En cola: X`) y páginas totales impresas (`Páginas impresas: Y`).
- **Barra de Control y Envío de Trabajos:**
  - **Control de impresora:** Botones **Iniciar Impresora / Pausar**, **Imprimir 1 Paso (Atender Frente)** y **Reiniciar Cola**.
  - **Encolar documento (`enqueue`):** Campo para el nombre del archivo (ej. `Tesis_Final.pdf`), selector de número de páginas (`1` a `10`) y botón **Encolar al Final**.
- **Área Principal:**
  - **Memoria Dinámica — Cola de Impresión (FIFO):** Tarjetas horizontales enlazadas con flechas (`siguiente ->`), señalando explícitamente qué nodo apunta **`FRENTE (DEQUEUE)`** (el siguiente en salir) y qué nodo apunta **`FINAL (ENQUEUE)`** (donde se enganchan los nuevos).
  - **Inspección de Punteros en Memoria y Trabajos Completados:** Tabla con las direcciones lógicas de cada nodo (`siguiente -> ID / None`) y lista de documentos ya impresos.

---

## Algoritmo: mantenerlo básico
La estructura `ColaImpresion` debe construirse manualmente con nodos enlazados (sin usar `collections.deque` ni `list` como almacenamiento interno), exponiendo operaciones puras en $O(1)$:

```python
class NodoDocumento:
    def __init__(self, doc_id, nombre, paginas):
        self.doc_id = doc_id
        self.nombre = nombre
        self.paginas_totales = paginas
        self.paginas_restantes = paginas
        self.siguiente = None

class ColaImpresion:
    def __init__(self):
        self.frente = None  # Apunta al primer nodo (sale primero)
        self.final = None   # Apunta al último nodo (entra por aquí)
        self.tamano = 0

    def enqueue(self, doc_id, nombre, paginas):
        nuevo = NodoDocumento(doc_id, nombre, paginas)
        if self.final is None:
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        if self.frente is None:
            return None
        atendido = self.frente
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return atendido
```

---

## Requisitos de código
- Mantener todo el código ejecutable en un único archivo `main.py` autocontenido dentro de `EstructurasLab\02_estructuras_lineales`.
- Separar la lógica en `NodoDocumento`, `ColaImpresion` y `MotorImpresora` (sin código de pantalla) y la vista en `construir_interfaz` (NiceGUI).
- Comentar en español las operaciones `enqueue`, `dequeue`, el manejo del caso límite cuando la cola queda vacía (`frente == None` y `final == None`) y el temporizador `ui.timer`.

---

## Instrucciones para el Agente de IA (freebuff)

> **Copia y entrega este bloque a tu agente de IA dentro de la carpeta `EstructurasLab\02_estructuras_lineales`:**
>
> "Actúa como un desarrollador senior de Python e instructor de estructuras de datos. Lee el archivo `BRIEF_2_LINEALES.md` en esta carpeta (`02_estructuras_lineales`) y construye la aplicación completa en **Python** y **NiceGUI**.
>
> Reglas obligatorias:
> 1. Implementa explícitamente las clases `NodoDocumento` (con puntero `siguiente`) y `ColaImpresion` (con punteros `frente` y `final`, métodos `enqueue` y `dequeue` en $O(1)$) sin usar listas o `deque` de Python como almacenamiento interno.
> 2. Implementa `MotorImpresora` que procese página por página el nodo ubicado en `frente` y ejecute `dequeue()` automáticamente cuando sus páginas lleguen a cero.
> 3. En la interfaz con NiceGUI y `ui.timer`, muestra horizontalmente los nodos enlazados indicando `FRENTE` y `FINAL`, sus punteros `siguiente`, formulario para encolar nuevos documentos y bitácora de trabajos terminados."