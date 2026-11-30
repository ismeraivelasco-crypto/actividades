# Laboratorio de Estructuras de Datos 💻🚀

Repositorio con tres implementaciones prácticas e interactivas de la materia de **Estructuras de Datos**, desarrolladas en **Python** con **NiceGUI**. Cada aplicación ejecuta su algoritmo paso a paso en el navegador para visualizar en tiempo real cómo se comportan las llamadas recursivas, colas y grafos ponderados en memoria.

| # | Tema | Carpeta | Aplicación | Estructura / Algoritmo |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Recursividad** | `01_recursividad/` | **HanoiStudio** 🗼 | Torres de Hanói ($T(n) = 2T(n - 1) + 1$) con visualización en vivo de la Pila de Llamadas (*Call Stack* LIFO). |
| **2** | **Estructuras Lineales** | `02_estructuras_lineales/` | **PrintQueue FIFO** 🖨️ | **Cola Enlazada Simple** (`frente` y `final`) bajo el principio *First In, First Out* ($O(1)$) aplicada a un servidor de impresión. |
| **3** | **Estructuras No Lineales** | `03_estructuras_no_lineales/` | **RutaCorta Dijkstra** 🗺️ | **Grafo Ponderado** con búsqueda de camino de costo mínimo mediante el **Algoritmo de Dijkstra** en SVG. |

## Estructura del Repositorio

Cada proyecto está organizado en su propia carpeta autocontenida junto con su aplicación ejecutable:

```text
EstructurasLab/
├── .gitignore                         # Ignora archivos temporales (__pycache__, .venv)
├── README.md                          # Documentación general del repositorio
├── requirements.txt                   # Dependencias del proyecto (nicegui)
├── 01_recursividad/
│   └── main.py                        # HanoiStudio (Torres de Hanói + Call Stack)
├── 02_estructuras_lineales/
│   └── main.py                        # PrintQueue FIFO (Cola enlazada de impresión)
└── 03_estructuras_no_lineales/
    └── main.py                        # RutaCorta Dijkstra (Grafo ponderado interactivo)
```

## Requisitos e Instalación en Cualquier Computadora

* **Python 3.10** o superior.
* Librería **NiceGUI** (única dependencia externa).

### Pasos para ejecutar en Windows (PowerShell / VS Code)

1. Abre PowerShell en la carpeta donde clonaste o descomprimiste el proyecto, crea un entorno virtual y habilita los permisos temporales de sesión:

   ```powershell
   python -m venv .venv
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

2. Instala las dependencias desde `requirements.txt`:

   ```powershell
   pip install -r requirements.txt
   ```

> **Nota:** Las tres aplicaciones abren una interfaz web local en **`http://127.0.0.1:8080`**. Ejecuta un proyecto a la vez y detén el servidor con **`Ctrl + C`** en la terminal antes de iniciar el siguiente.

## 1. Recursividad — `01_recursividad/main.py` (HanoiStudio)

Visualizador paso a paso del problema clásico de las **Torres de Hanói**, mostrando cómo la recursividad divide un problema de $n$ discos en dos subproblemas de $n - 1$ discos.

### Ejecución

```powershell
python 01_recursividad/main.py
```

### Conceptos clave

* **Caso Base ($n = 1$):** Mueve directamente el disco superior de la torre origen a la torre destino.
* **Relación de recurrencia:** Ejecuta exactamente $2^n - 1$ movimientos mínimos con complejidad temporal $O(2^n)$.
* **Monitor de Pila de Llamadas (*Call Stack*):** Muestra en tiempo real cada marco apilado (`TOP`) y el nivel de profundidad alcanzado.

## 2. Estructuras Lineales — `02_estructuras_lineales/main.py` (PrintQueue FIFO)

Simulador de gestión de trabajos de impresión construido desde cero mediante una **Cola Enlazada Simple** con punteros explícitos al inicio (`frente`) y al final (`final`).

### Ejecución

```powershell
python 02_estructuras_lineales/main.py
```

### Conceptos clave

* **Principio FIFO (*First In, First Out*):** El primer documento en entrar a la fila es siempre el primero en ser procesado.
* **Operaciones en $O(1)$:** Tanto encolar (`enqueue` al final) como desencolar (`dequeue` desde el frente) se ejecutan en tiempo constante sin desplazar elementos.
* **Gestión de punteros:** Visualiza cómo `frente` y `final` se actualizan dinámicamente cuando la cola se vacía o recibe nuevos documentos.

## 3. Estructuras No Lineales — `03_estructuras_no_lineales/main.py` (RutaCorta Dijkstra)

Visualizador interactivo de un **Grafo Ponderado** (red de ciudades conectadas por carreteras con distancias en kilómetros) que calcula la ruta óptima entre dos puntos.

### Ejecución

```powershell
python 03_estructuras_no_lineales/main.py
```

### Conceptos clave

* **Aristas con peso:** A diferencia de BFS (que cuenta saltos), considera el costo acumulado de cada tramo.
* **Relajación de aristas:** Actualiza la tabla de distancias mínimas cada vez que descubre un camino más corto hacia un nodo vecino.
* **Reconstrucción de ruta:** Ilumina sobre el diagrama SVG los nodos explorados y el camino óptimo final.