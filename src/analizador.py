import pandas as pd
from sklearn.cluster import KMeans


class AnalizadorVial:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def resumen_general(self) -> dict:
        return {
            "total_registros": len(self.df),
            "alcaldias_unicas": self.df["alcaldia_norm"].nunique(),
            "colonias_unicas": self.df["colonia_norm"].nunique(),
            "anios": sorted(self.df["anio"].unique().tolist()),
        }

    def top_alcaldias(self, n: int = 10) -> pd.Series:
        return self.df["alcaldia_norm"].value_counts().head(n)

    def horas_criticas(self) -> pd.Series:
        return self.df["hora"].value_counts().sort_index()

    def dias_semana(self) -> pd.Series:
        orden = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
        conteo = self.df["dia_semana"].value_counts()
        return conteo.reindex([d for d in orden if d in conteo.index])

    def tipos_incidente(self, n: int = 8) -> pd.Series:
        return self.df["incidente_c4"].value_counts().head(n)

    def cluster_zonas_riesgo(self, n_clusters: int = 6) -> tuple[pd.DataFrame, pd.DataFrame]:
        coords = self.df[["latitud", "longitud"]].dropna()
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        df_clustered = self.df.loc[coords.index].copy()
        df_clustered["cluster_riesgo"] = kmeans.fit_predict(coords)

        centroides = pd.DataFrame(
            kmeans.cluster_centers_, columns=["latitud_centro", "longitud_centro"]
        )
        centroides["total_incidentes"] = (
            df_clustered["cluster_riesgo"].value_counts().sort_index().values
        )
        return df_clustered, centroides