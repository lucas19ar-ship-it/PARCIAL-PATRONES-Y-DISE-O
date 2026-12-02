# SERF - Sistema Empresarial de Gestión de Reportes Financieros

Aplicación web desarrollada en **Python (Flask)** para **FinanCorp S.A.**. Integra las ventas e inventarios de las filiales (que envían sus datos en formatos distintos) y genera reportes financieros corporativos de forma automática, con formato estandarizado y firma digital.

**Curso:** Patrones y Diseño de Software · **Evaluación parcial**

**Integrantes:**
- 	Amasifuen Rivera, Lucas Salomon
-   Cordova Olivares, William Joel
- 	Huamani Cáceres, Christian Fernando
-   Yujra Mamani, Daner Jose

---

## 1. Acceso al sistema

| Campo | Valor |
|---|---|
| Usuario | `admin` |
| Contraseña | `admin123` |

> Es un usuario de prueba creado automáticamente la primera vez que se ejecuta el sistema.

---

## 2. Requisitos

- **Windows, macOS o Linux**
- **Python 3.11 o superior** (descargar de https://www.python.org). En Windows, durante la instalación marcar **"Add python.exe to PATH"**.
- **Visual Studio Code** (recomendado) con la extensión **Python**
- Conexión a internet (el diseño carga Bootstrap y Chart.js desde un CDN)

---

## 3. Instalación y ejecución

### Opción A: con Visual Studio Code (sin comandos)

1. **File → Open Folder** y abrir la carpeta del proyecto (la que contiene `run.py`, `requirements.txt`, `app` y `data`).
2. Presionar `Ctrl+Shift+P` y elegir **Python: Create Environment**.
3. Elegir **Venv**, seleccionar la versión de Python y **marcar `requirements.txt`**. Presionar OK y esperar a que termine la instalación.
4. Abrir `run.py` y presionar el botón **▶ (Run Python File)**.
5. Cuando aparezca `Running on http://127.0.0.1:5000` en el terminal, abrir esa dirección en el navegador.

### Opción B: con terminal

Desde la carpeta del proyecto (en PowerShell de Windows):

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

En macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

Luego abrir http://127.0.0.1:5000

> Si PowerShell bloquea la activación del entorno, ejecutar una vez:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 4. Primer uso (recorrido sugerido)

1. Iniciar sesión con `admin` / `admin123`.
2. Ir a **Ventas** y presionar **Importar ventas**. Esto lee los archivos de `data/` (CSV de Perú y JSON de España) con los **Adapters** y los guarda en la base de datos.
3. Volver al **Dashboard**: se muestran los ingresos, el gráfico de evolución y el estado del inventario.
4. Ir a **Productos** para registrar nuevos productos importados y ver sus unidades vendidas.
5. Ir a **Reportes financieros**, elegir una filial y generar el reporte (con marca de agua y firma digital opcionales).

La base de datos (SQLite) se crea sola en la carpeta `instance/` la primera vez que se ejecuta. Para reiniciar los datos basta con borrar `instance/serf.db`.

---

## 5. Pruebas unitarias

### Con Visual Studio Code
1. `Ctrl+Shift+P` → **Python: Configure Tests** → elegir **pytest** → carpeta **tests**.
2. Abrir el panel **Testing** (ícono del matraz) y presionar **▶ Run Tests**.

### Con terminal (con el entorno activado)

```powershell
pytest -v
```

Las pruebas usan una base de datos en memoria y archivos temporales, por lo que no modifican los datos reales.

---

## 6. Patrones de diseño aplicados

| Patrón | Tipo | Para qué se usa | Archivo |
|---|---|---|---|
| **Singleton** | Creacional | Configuración centralizada accesible desde todo el sistema | `app/config/configuracion.py` |
| **Prototype** | Creacional | Clonar la plantilla base de reportes para cada país | `app/patterns/plantilla_reporte.py` |
| **Factory Method** | Creacional | Crear la plantilla de reporte propia de cada filial | `app/patterns/fabrica_reportes.py` |
| **Builder** | Creacional | Construir reportes complejos paso a paso | `app/patterns/builder.py` |
| **Adapter** | Estructural | Unificar datos de ventas que llegan en CSV y JSON | `app/adapters/` |
| **Composite** | Estructural | Reportes con secciones y subsecciones (jerarquía) | `app/patterns/composite.py` |
| **Decorator** | Estructural | Agregar marca de agua y firma digital sin modificar el reporte | `app/patterns/decorator.py` |
| **Facade** | Estructural | Interfaz simple para generar un reporte completo | `app/services/reportes_facade.py` |

Además se aplican los principios **SOLID** (responsabilidad única en servicios y rutas, abierto/cerrado en adaptadores y fábricas).

---

## 7. Estructura del proyecto

```
├── app/
│   ├── adapters/     # Adapter: lectura de CSV y JSON
│   ├── config/       # Singleton: configuración central
│   ├── models/       # Modelos de base de datos (SQLAlchemy)
│   ├── patterns/     # Prototype, Factory Method, Composite, Builder, Decorator
│   ├── routes/       # Rutas web (login, dashboard, productos, ventas, reportes)
│   ├── services/     # Facade, importador de ventas, resumen del dashboard
│   ├── static/       # Estilos CSS
│   └── templates/    # Pantallas HTML
├── data/             # Archivos de ventas de ejemplo (CSV y JSON)
├── tests/            # Pruebas unitarias (pytest)
├── requirements.txt  # Librerías necesarias
└── run.py            # Punto de entrada
```

---

## 8. Solución de problemas

| Problema | Solución |
|---|---|
| `No module named 'flask'` | No se instaló el entorno. Repetir el paso 3 de la instalación y verificar con **Python: Select Interpreter** que esté elegido el entorno `.venv` o `venv`. |
| El botón ▶ no aparece o `python` no se reconoce | Falta Python o no se marcó "Add to PATH". Reinstalar Python. |
| El navegador no abre la página | El servidor no está corriendo. Revisar el terminal y volver a ejecutar `run.py`. |
| El Dashboard aparece vacío | Ir a **Ventas** y presionar **Importar ventas**. |
| El puerto 5000 está ocupado | Cerrar otras ejecuciones del sistema (`Ctrl+C` en su terminal) y volver a ejecutar. |