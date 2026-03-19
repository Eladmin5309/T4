import matplotlib.pyplot as plt
import numpy as np
import math
import statistics as stats

# Parámetros
lam = 1  # Promedio de accidentes (1000 * 0.001)

def poisson_prob(k, lam):
    return (math.exp(-lam) * (lam**k)) / math.factorial(k)

# Cálculo de P(X >= 2)
p_0 = poisson_prob(0, lam)
p_1 = poisson_prob(1, lam)
p_al_menos_2 = 1 - (p_0 + p_1)

print("-" * 50)
print("PROBLEMA: La probabilida que un auto se accidente es de 0,001, pero entre las 4pm y 6pm un gran numero de autos pasan por la interseccion, alrededor de 1000, cual es la probabilidad que ocurran 2 o mas accidentes?")
print("-" * 50)
print(f"Promedio de accidentes (λ): {lam}")
print(f"P(X=0): {p_0:.4f}")
print(f"P(X=1): {p_1:.4f}")
print(f"Probabilidad de 2 o más accidentes P(X >= 2): {p_al_menos_2:.4f}")
print("-" * 30)

# --- GRÁFICA ---
x_vals = np.arange(0, 7) # Graficamos hasta 6 accidentes para ver la cola
probs = [poisson_prob(k, lam) for k in x_vals]

plt.figure(figsize=(10, 6))
colors = ['lightgray', 'lightgray', 'salmon', 'salmon', 'salmon', 'salmon', 'salmon']
bars = plt.bar(x_vals, probs, color=colors, edgecolor='black', alpha=0.7)

plt.title('Distribución de Poisson (λ = 1): Accidentes de Auto')
plt.xlabel('Número de Accidentes (k)')
plt.ylabel('Probabilidad P(X=k)')
plt.xticks(x_vals)

# Añadir leyenda manual para los colores
from matplotlib.lines import Line2D
legend_elements = [Line2D([0], [0], color='lightgray', lw=4, label='P(X < 2)'),
                   Line2D([0], [0], color='salmon', lw=4, label='P(X ≥ 2)')]
plt.legend(handles=legend_elements)

# Mostrar valores
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.005, f"{yval:.4f}", ha='center')

plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.show()