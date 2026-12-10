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