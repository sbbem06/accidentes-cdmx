import re
import unicodedata
import pandas as pd


class ProcesadorVialCDMX:
    def __init__(self, df_accidentes: pd.DataFrame, df_cp: pd.DataFrame):
        self.df_accidentes = df_accidentes.copy()
        self.df_cp = df_cp.copy()
        self.df_limpio = None

    @staticmethod
    def _normalizar_texto(serie: pd.Series) -> pd.Series:
        return (
            serie.fillna("")
            .astype(str)
            .str.upper()
            .str.strip()
            .apply(
                lambda x: "".join(
                    c
                    for c in unicodedata.normalize("NFD", x)
                    if unicodedata.category(c) != "Mn"
                )
            )
        )

    def limpiar_datos(self) -> pd.DataFrame:
        df = self.df_accidentes.copy()

        # Usamos alcaldia_catalogo y respaldamos con alcaldia_inicio
        df["alcaldia"] = df["alcaldia_catalogo"].fillna(df["alcaldia_inicio"])
        df = df.dropna(subset=["alcaldia", "latitud", "longitud"]).copy()
        df = df[df["alcaldia"].astype(str).str.upper() != "NA"]

        # Filtrar coordenadas válidas dentro de la CDMX
        df["latitud"] = pd.to_numeric(df["latitud"], errors="coerce")
        df["longitud"] = pd.to_numeric(df["longitud"], errors="coerce")
        df = df[
            df["latitud"].between(19.0, 19.65)
            & df["longitud"].between(-99.4, -98.9)
        ].copy()

        df["alcaldia_norm"] = self._normalizar_texto(df["alcaldia"])
        df["colonia_norm"] = self._normalizar_texto(
            df["colonia_catalogo"].fillna("SIN COLONIA")
        )

        # Extraer hora y año
        df["hora"] = pd.to_datetime(
            df["hora_creacion"], format="%H:%M:%S", errors="coerce"
        ).dt.hour
        df["anio"] = pd.to_datetime(
            df["fecha_creacion"], errors="coerce"
        ).dt.year
        df = df.dropna(subset=["hora", "anio"]).copy()
        df["hora"] = df["hora"].astype(int)
        df["anio"] = df["anio"].astype(int)

        self.df_limpio = df
        return self.df_limpio

    def enriquecer_con_cp(self) -> pd.DataFrame:
        if self.df_limpio is None:
            self.limpiar_datos()

        # Extraer códigos postales de CDMX (01000 a 16999) y cruzar por alcaldía
        alcaldias_cdmx = self.df_limpio["alcaldia_norm"].unique()
        registros_cp = []

        for linea in self.df_cp["linea_cruda"].fillna("").astype(str):
            match_cp = re.search(r"\b(0[1-9]\d{3}|1[0-6]\d{3})\b", linea)
            if match_cp:
                linea_norm = "".join(
                    c
                    for c in unicodedata.normalize("NFD", linea.upper())
                    if unicodedata.category(c) != "Mn"
                )
                for alc in alcaldias_cdmx:
                    if alc and alc in linea_norm:
                        registros_cp.append(
                            {"alcaldia_norm": alc, "cp": match_cp.group(1)}
                        )
                        break

        if registros_cp:
            df_cps_cdmx = pd.DataFrame(registros_cp).drop_duplicates()
            resumen_cp = (
                df_cps_cdmx.groupby("alcaldia_norm")
                .agg(
                    total_cps_alcaldia=("cp", "count"),
                    cp_ejemplo=("cp", "first"),
                )
                .reset_index()
            )
            self.df_limpio = pd.merge(
                self.df_limpio, resumen_cp, on="alcaldia_norm", how="left"
            )
        else:
            self.df_limpio["total_cps_alcaldia"] = 0

        return self.df_limpio