import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


class VisualizadorVial:
    def __init__(self, df: pd.DataFrame, ruta_salida: str = "output"):
        self.df = df
        self.ruta_salida = ruta_salida
        os.makedirs(self.ruta_salida, exist_ok=True)
        sns.set_theme(style="whitegrid")

    def graficar_alcaldias(self, serie_alcaldias: pd.Series):
        plt.figure(figsize=(10, 6))
        sns.barplot(
            x=serie_alcaldias.values,
            y=serie_alcaldias.index,
            hue=serie_alcaldias.index,
            palette="viridis",
            legend=False,
        )
        plt.title("Top 10 Alcaldías con Mayor Incidencia Vial en CDMX (2022-2024)", fontsize=13, fontweight="bold")
        plt.xlabel("Número de Incidentes Reportados")
        plt.ylabel("Alcaldía")
        plt.tight_layout()
        plt.savefig(f"{self.ruta_salida}/1_top_alcaldias.png", dpi=300)
        plt.close()

    def graficar_horas(self, serie_horas: pd.Series):
        plt.figure(figsize=(10, 5))
        sns.lineplot(x=serie_horas.index, y=serie_horas.values, marker="o", linewidth=2.5, color="#c0392b")
        plt.fill_between(serie_horas.index, serie_horas.values, color="#c0392b", alpha=0.15)
        plt.title("Distribución Horaria de Incidentes Viales en CDMX", fontsize=13, fontweight="bold")
        plt.xlabel("Hora del Día (00:00 - 23:00 hrs)")
        plt.ylabel("Cantidad de Incidentes")
        plt.xticks(range(0, 24))
        plt.tight_layout()
        plt.savefig(f"{self.ruta_salida}/2_distribucion_horaria.png", dpi=300)
        plt.close()

    def graficar_tipos_incidente(self, serie_tipos: pd.Series):
        plt.figure(figsize=(10, 5))
        sns.barplot(
            x=serie_tipos.values,
            y=serie_tipos.index,
            hue=serie_tipos.index,
            palette="magma",
            legend=False,
        )
        plt.title("Principales Tipos de Incidentes Viales Reportados por C5", fontsize=13, fontweight="bold")
        plt.xlabel("Cantidad de Incidentes")
        plt.ylabel("Tipo de Incidente")
        plt.tight_layout()
        plt.savefig(f"{self.ruta_salida}/3_tipos_incidente.png", dpi=300)
        plt.close()

    def graficar_clusters_mapa(self, df_clustered: pd.DataFrame, centroides: pd.DataFrame):
        plt.figure(figsize=(9, 9))
        muestra = df_clustered.sample(min(15000, len(df_clustered)), random_state=42)
        sns.scatterplot(
            data=muestra,
            x="longitud",
            y="latitud",
            hue="cluster_riesgo",
            palette="tab10",
            alpha=0.45,
            s=12,
        )
        plt.scatter(
            centroides["longitud_centro"],
            centroides["latitud_centro"],
            c="black",
            s=180,
            marker="X",
            label="Centroides (Zonas Críticas)",
        )
        plt.title("Agrupamiento Espacial (K-Means) de Incidentes Viales en CDMX", fontsize=13, fontweight="bold")
        plt.xlabel("Longitud")
        plt.ylabel("Latitud")
        plt.legend(title="Clúster Geográfico", loc="upper left")
        plt.tight_layout()
        plt.savefig(f"{self.ruta_salida}/4_clusters_cdmx.png", dpi=300)
        plt.close()