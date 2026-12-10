import pandas as pd


class CargadorDatos:
    def __init__(self, ruta_accidentes: str, ruta_cp: str):
        self.ruta_accidentes = ruta_accidentes
        self.ruta_cp = ruta_cp

    def cargar_accidentes(self) -> pd.DataFrame:
        return pd.read_csv(self.ruta_accidentes, low_memory=False)

    def cargar_codigos_postales(self) -> pd.DataFrame:
        # Leemos el archivo de SEPOMEX línea por línea para evitar problemas de encabezados rotos
        with open(self.ruta_cp, "r", encoding="latin-1", errors="ignore") as f:
            lineas = [linea.strip() for linea in f if linea.strip()]
        return pd.DataFrame({"linea_cruda": lineas})