# =============================================================
# ANÁLISIS DE TEMPERATURA GLOBAL - TP Organización Empresarial
# UTN - Tecnicatura Universitaria en Programación
# =============================================================
# Descripción:
#   Procesa el dataset de variaciones de temperatura global (GCAG)
#   para calcular indicadores estadísticos y generar un gráfico
#   de la evolución de la temperatura desde 1850 hasta la actualidad.
#
# Dataset: annual.csv (fuente GCAG)
# Temperatura base de referencia: 14°C
# La columna "Mean" representa la variación respecto a los 14°C base.
# =============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# -------------------------------------------------------------
# 1. CARGA Y FILTRADO DE DATOS
# -------------------------------------------------------------

# Cargamos el CSV completo
df = pd.read_csv("../datos/annual.csv")

# Filtramos solo la fuente GCAG (cobertura 1850-2026, la más completa)
df = df[df["Source"] == "GCAG"].copy()

# Calculamos la temperatura real sumando la variación a los 14°C base
TEMPERATURA_BASE = 14.0
df["Temperatura"] = TEMPERATURA_BASE + df["Mean"]

# Ordenamos por año por si el CSV no estuviera en orden
df = df.sort_values("Year").reset_index(drop=True)

# -------------------------------------------------------------
# 2. INDICADORES ESTADÍSTICOS
# -------------------------------------------------------------

# Año con temperatura máxima
idx_max = df["Temperatura"].idxmax()
anio_max = df.loc[idx_max, "Year"]
temp_max = df.loc[idx_max, "Temperatura"]

# Año con temperatura mínima
idx_min = df["Temperatura"].idxmin()
anio_min = df.loc[idx_min, "Year"]
temp_min = df.loc[idx_min, "Temperatura"]

# Promedio general de temperatura
temp_promedio = df["Temperatura"].mean()

# Mostramos los resultados en consola
print("=" * 55)
print("  INDICADORES DE TEMPERATURA GLOBAL (fuente: GCAG)")
print("=" * 55)
print(f"  Temperatura base de referencia : {TEMPERATURA_BASE}°C")
print(f"  Período analizado              : {df['Year'].min()} – {df['Year'].max()}")
print(f"  Total de registros             : {len(df)} años")
print("-" * 55)
print(f"  Año con temperatura MÁXIMA     : {anio_max} ({temp_max:.4f}°C)")
print(f"  Año con temperatura MÍNIMA     : {anio_min} ({temp_min:.4f}°C)")
print(f"  Temperatura PROMEDIO histórica : {temp_promedio:.4f}°C")
print("=" * 55)

# -------------------------------------------------------------
# 3. GRÁFICO DE EVOLUCIÓN DE TEMPERATURA
# -------------------------------------------------------------

fig, ax = plt.subplots(figsize=(14, 6))
fig.patch.set_facecolor("#0f1117")
ax.set_facecolor("#0f1117")

# Área sombreada bajo la curva, coloreada según si está sobre/bajo el promedio
# Llenamos en rojo (calor) por encima del promedio y en azul (frío) por debajo
ax.fill_between(
    df["Year"], df["Temperatura"], temp_promedio,
    where=(df["Temperatura"] >= temp_promedio),
    interpolate=True,
    color="#e05c4b", alpha=0.45, label="Por encima del promedio"
)
ax.fill_between(
    df["Year"], df["Temperatura"], temp_promedio,
    where=(df["Temperatura"] < temp_promedio),
    interpolate=True,
    color="#4b9de0", alpha=0.45, label="Por debajo del promedio"
)

# Línea principal de temperatura
ax.plot(
    df["Year"], df["Temperatura"],
    color="#f0e6d3", linewidth=1.2, zorder=3
)

# Línea horizontal del promedio histórico
ax.axhline(
    temp_promedio, color="#aaaaaa", linewidth=0.9,
    linestyle="--", alpha=0.7, label=f"Promedio histórico ({temp_promedio:.2f}°C)"
)

# Marcadores para el año más cálido y más frío
ax.scatter(anio_max, temp_max, color="#ff6b52", s=80, zorder=5)
ax.annotate(
    f"Máx: {temp_max:.2f}°C\n({int(anio_max)})",
    xy=(anio_max, temp_max),
    xytext=(anio_max - 18, temp_max + 0.08),
    color="#ff9e8e", fontsize=8.5,
    arrowprops=dict(arrowstyle="->", color="#ff9e8e", lw=0.8)
)

ax.scatter(anio_min, temp_min, color="#52a8ff", s=80, zorder=5)
ax.annotate(
    f"Mín: {temp_min:.2f}°C\n({int(anio_min)})",
    xy=(anio_min, temp_min),
    xytext=(anio_min + 5, temp_min - 0.1),
    color="#8ec8ff", fontsize=8.5,
    arrowprops=dict(arrowstyle="->", color="#8ec8ff", lw=0.8)
)

# Títulos y etiquetas
ax.set_title(
    "Evolución de la Temperatura Global (1850–2026)",
    color="#f0e6d3", fontsize=15, fontweight="bold", pad=16
)
ax.set_xlabel("Año", color="#aaaaaa", fontsize=11)
ax.set_ylabel("Temperatura (°C)", color="#aaaaaa", fontsize=11)

# Estilo de los ejes
ax.tick_params(colors="#aaaaaa", labelsize=9)
for spine in ax.spines.values():
    spine.set_edgecolor("#333333")

ax.xaxis.set_major_locator(ticker.MultipleLocator(20))
ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.1f°C"))
ax.grid(axis="y", color="#333333", linewidth=0.5, alpha=0.6)

# Leyenda
legend = ax.legend(
    loc="upper left", fontsize=9,
    facecolor="#1a1d26", edgecolor="#444444", labelcolor="#cccccc"
)

plt.tight_layout()

# Guardamos el gráfico en la carpeta /resultados
plt.savefig("../resultados/grafico_temperatura.png", dpi=150, bbox_inches="tight")
print("\n  Gráfico guardado en: ../resultados/grafico_temperatura.png")

plt.show()