# Análisis Espacio-Temporal y Agrupamiento de Incidentes Viales en la CDMX

Sistema modular desarrollado en Python bajo el paradigma de **Programación Orientada a Objetos (POO)** para la limpieza, enriquecimiento territorial, análisis estadístico y agrupamiento espacial (*K-Means*) de **504,237 registros** de incidentes viales reportados por el C5 en la Ciudad de México (2021–2024), integrados con el catálogo oficial de Códigos Postales de SEPOMEX.

## Estructura del Proyecto

```text
accidentes-cdmx/
├── data/                    # Datasets de entrada (C5 CDMX y SEPOMEX)
├── output/                  # Gráficas generadas en alta resolución (300 DPI)
├── src/
│   ├── __init__.py
│   ├── cargador.py          # Clase CargadorDatos: ingesta de archivos CSV
│   ├── procesador.py        # Clase ProcesadorVialCDMX: limpieza y cruce con CPs
│   ├── analizador.py        # Clase AnalizadorVial: métricas y clustering K-Means
│   └── visualizador.py      # Clase VisualizadorVial: generación de gráficas
├── README.md                # Documentación del sistema
├── main.py                  # Orquestador principal del flujo de ejecución
├── pyproject.toml           # Configuración y dependencias del proyecto
└── uv.lock                  # Árbol exacto de dependencias resueltas por uv
```

---

## Requisitos Previos

* **Python 3.12** o superior.
* Gestor de entornos y paquetes **uv** (recomendado) o `pip` estándar.
* Bibliotecas principales: `pandas`, `numpy`, `matplotlib`, `seaborn` y `scikit-learn`.

---

## Instalación

### 1. Clonar el repositorio
```bash
git clone [https://github.com/sbbem06/accidentes-cdmx.git](https://github.com/sbbem06/accidentes-cdmx.git)
cd accidentes-cdmx
```

### 2. Crear el entorno virtual e instalar dependencias

**Opción A: Usando `uv` (Recomendado)**
```bash
uv sync
source .venv/bin/activate
```
*(En Windows PowerShell usa: `.venv\Scripts\Activate.ps1`)*

**Opción B: Usando `pip` tradicional**
```bash
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib seaborn scikit-learn
```

### 3. Preparar los archivos de datos
El repositorio ya incluye el catálogo `data/CodigosPostales.csv`. Debido al límite de tamaño de archivos de GitHub (100 MB), el archivo histórico de incidentes del C5 no está alojado directamente en el repositorio:

1. Descarga el conjunto de datos **"Incidentes viales reportados por C5"** desde el [Portal de Datos Abiertos de la CDMX](https://datos.cdmx.gob.mx/).
2. Guarda o renombra el archivo como `inViales_2022_2024.csv` dentro de la carpeta `data/`.

---

## Guía de Uso

Con el entorno virtual activado y los archivos CSV dentro de `data/`, ejecuta el script principal desde la raíz del proyecto:

```bash
python main.py
```

### Salidas del Programa
1. **En Consola:** Imprime el resumen general de registros válidos, el ranking de las 10 alcaldías con mayor incidencia, el desglose por día de la semana, los principales tipos de incidentes y las coordenadas de los 6 centroides de riesgo calculados por *K-Means*.
2. **En la carpeta `output/`:** Genera y guarda automáticamente cuatro visualizaciones en formato `.png` (300 DPI):
   * `1_top_alcaldias.png`: Gráfico de barras con las 10 demarcaciones más afectadas.
   * `2_distribucion_horaria.png`: Serie temporal por hora del día (00:00 a 23:00 hrs).
   * `3_tipos_incidente.png`: Frecuencia de incidentes según clasificación del C4/C5.
   * `4_clusters_cdmx.png`: Mapa de dispersión geográfica con los 6 clústeres de siniestralidad y sus centroides.

---

## Documentación Técnica (Arquitectura POO)

El sistema sigue el principio de **responsabilidad única**, dividiendo el flujo de ciencia de datos en cuatro clases independientes dentro del paquete `src/`:

### 1. `CargadorDatos` (`src/cargador.py`)
Encapsula la lectura de las fuentes de datos crudas.
* `cargar_accidentes() -> pd.DataFrame`: Carga el archivo CSV masivo de incidentes del C5 optimizando el manejo de tipos en memoria.
* `cargar_codigos_postales() -> pd.DataFrame`: Lee el catálogo de SEPOMEX línea por línea con codificación `latin-1` para evitar errores causados por encabezados legales irregulares.

### 2. `ProcesadorVialCDMX` (`src/procesador.py`)
Realiza la depuración, validación espacial y enriquecimiento territorial.
* `_normalizar_texto(serie) -> pd.Series`: Método estático que convierte cadenas a mayúsculas, elimina espacios sobrantes y remueve acentos mediante normalización Unicode (`NFD`).
* `limpiar_datos() -> pd.DataFrame`: Filtra registros sin alcaldía o coordenadas, restringe puntos geográficos al polígono válido de la CDMX (latitud $[19.0, 19.65]$, longitud $[-99.4, -98.9]$) y extrae `hora` y `anio`.
* `enriquecer_con_cp() -> pd.DataFrame`: Extrae códigos postales válidos de la CDMX (`01000`–`16999`) mediante expresiones regulares y los cruza por alcaldía con el dataset de incidentes.

### 3. `AnalizadorVial` (`src/analizador.py`)
Ejecuta los cálculos estadísticos y el modelado de aprendizaje no supervisado.
* `resumen_general() -> dict`: Devuelve métricas globales (total de registros limpios, alcaldías, colonias y años cubiertos).
* `top_alcaldias(n)`, `horas_criticas()`, `dias_semana()`, `tipos_incidente(n)`: Calculan distribuciones de frecuencia ordenadas.
* `cluster_zonas_riesgo(n_clusters=6) -> tuple[DataFrame, DataFrame]`: Entrena un modelo `KMeans` de `scikit-learn` sobre las coordenadas `(latitud, longitud)` para asignar cada accidente a un clúster y calcular sus centroides geográficos.

### 4. `VisualizadorVial` (`src/visualizador.py`)
Gestiona la exportación gráfica de los resultados utilizando `Matplotlib` y `Seaborn`.
* Contiene los métodos `graficar_alcaldias()`, `graficar_horas()`, `graficar_tipos_incidente()` y `graficar_clusters_mapa()`, encargados de formatear ejes, paletas de color y exportar los archivos en alta resolución dentro de `output/`.