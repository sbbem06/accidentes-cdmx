from src.cargador import CargadorDatos
from src.procesador import ProcesadorVialCDMX
from src.analizador import AnalizadorVial
from src.visualizador import VisualizadorVial


def main():
    print("=== SISTEMA DE ANÁLISIS DE INCIDENTES VIALES CDMX ===")
    cargador = CargadorDatos("data/inViales_2022_2024.csv", "data/CodigosPostales.csv")
    df_acc = cargador.cargar_accidentes()
    df_cp = cargador.cargar_codigos_postales()

    procesador = ProcesadorVialCDMX(df_acc, df_cp)
    df_limpio = procesador.enriquecer_con_cp()

    analizador = AnalizadorVial(df_limpio)
    resumen = analizador.resumen_general()
    top_alc = analizador.top_alcaldias()
    horas = analizador.horas_criticas()
    dias = analizador.dias_semana()
    tipos = analizador.tipos_incidente()
    df_clusters, centroides = analizador.cluster_zonas_riesgo(n_clusters=6)

    print("\n[1] RESUMEN GENERAL:")
    for k, v in resumen.items():
        print(f"  - {k}: {v}")

    print("\n[2] TOP 10 ALCALDÍAS:")
    print(top_alc.to_string())

    print("\n[3] INCIDENTES POR DÍA DE LA SEMANA:")
    print(dias.to_string())

    print("\n[4] TOP TIPOS DE INCIDENTE:")
    print(tipos.to_string())

    print("\n[5] CENTROIDES DE ZONAS DE RIESGO (K-MEANS):")
    print(centroides.to_string())

    vis = VisualizadorVial(df_limpio)
    vis.graficar_alcaldias(top_alc)
    vis.graficar_horas(horas)
    vis.graficar_tipos_incidente(tipos)
    vis.graficar_clusters_mapa(df_clusters, centroides)
    print("\nGráficas guardadas exitosamente en la carpeta /output.")


if __name__ == "__main__":
    main()