import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ARCHIVO_ENTRADA = "equiposChampions.csv"
ARCHIVO_SALIDA = "tabla_posiciones.csv"
ARCHIVO_GRAFICA = "grafica_puntos.png"

# 1. Leer el archivo con NumPy
# Columnas: 0 equipo, 1 pais, 2 ganados, 3 empatados, 4 perdidos, 5 goles_favor, 6 goles_contra
equipos = np.loadtxt(ARCHIVO_ENTRADA, delimiter=",", skiprows=1, usecols=0,
                     dtype=str, encoding="utf-8")
datos = np.loadtxt(ARCHIVO_ENTRADA, delimiter=",", skiprows=1,
                   usecols=(2, 3, 4, 5, 6), dtype=int, encoding="utf-8")

ganados = datos[:, 0]
empatados = datos[:, 1]
perdidos = datos[:, 2]
goles_favor = datos[:, 3]
goles_contra = datos[:, 4]

# 2. Puntos: 3 por victoria, 1 por empate, 0 por derrota
puntos = 3 * ganados + 1 * empatados + 0 * perdidos

# 3. Diferencia de goles
diferencia = goles_favor - goles_contra

# 4. Guardar resultados (ordenados por puntos y, en caso de empate, por diferencia de goles)
orden = np.lexsort((-diferencia, -puntos))
equipos_ord = equipos[orden]
puntos_ord = puntos[orden]
diferencia_ord = diferencia[orden]

with open(ARCHIVO_SALIDA, "w", encoding="utf-8") as f:
    f.write("equipo,puntos,diferencia_goles\n")
    for e, p, d in zip(equipos_ord, puntos_ord, diferencia_ord):
        f.write(f"{e},{p},{d}\n")

# 5. Gráfica de barras con Matplotlib
fig, ax = plt.subplots(figsize=(12, 7))
ax.bar(equipos_ord, puntos_ord, color="tab:blue")
ax.set_title("Puntos obtenidos por equipo - Champions League")
ax.set_xlabel("Equipo")
ax.set_ylabel("Puntos")
ax.set_xticks(range(len(equipos_ord)))
ax.set_xticklabels(equipos_ord, rotation=60, ha="right")
ax.grid(axis="y", linestyle="--", alpha=0.5)
fig.tight_layout()
fig.savefig(ARCHIVO_GRAFICA, dpi=150)
plt.close(fig)

print(f"Equipos procesados: {len(equipos)}")
print(f"Resultados guardados en {ARCHIVO_SALIDA} y gráfica en {ARCHIVO_GRAFICA}")
