import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# --- PARTE 1: CÁLCULOS ---
# a) Área a la derecha de z = 1.84
# P(Z > 1.84) = 1 - P(Z <= 1.84)
z_a = 1.84
area_a = 1 - norm.cdf(z_a)

# b) Área entre z = -1.97 y z = 0.86
# P(-1.97 < Z < 0.86) = P(Z < 0.86) - P(Z < -1.97)
z_b1, z_b2 = -1.97, 0.86
area_b = norm.cdf(z_b2) - norm.cdf(z_b1)

print("-" * 50)
print("Ejemplo 6.2: Dada una distribución normal estándar, calcule el área bajo la curva que se localizaa) a la derecha de z = 1.84, yb) entre z = -1.97 y z = 0.86.")
print("-" * 50)
print(f"a) Área a la derecha de z = {z_a}:")
print(f"   P(Z > 1.84) = {area_a:.410}") # Aproximadamente 0.0329
print(f"\nb) Área entre z = {z_b1} y z = {z_b2}:")
print(f"   P(-1.97 < Z < 0.86) = {area_b:.4f}") # Aproximadamente 0.7825
print("-" * 30)

# --- PARTE 2: GRÁFICAS ---
x = np.linspace(-4, 4, 1000)
y = norm.pdf(x)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))

# Gráfica A
ax1.plot(x, y, 'black', lw=2)
x_fill_a = np.linspace(z_a, 4, 100)
ax1.fill_between(x_fill_a, norm.pdf(x_fill_a), color='red', alpha=0.5, label=f'Área = {area_a:.4f}')
ax1.set_title(f'Área a la derecha de z = {z_a}')
ax1.legend()

# Gráfica B
ax2.plot(x, y, 'black', lw=2)
x_fill_b = np.linspace(z_b1, z_b2, 100)
ax2.fill_between(x_fill_b, norm.pdf(x_fill_b), color='green', alpha=0.5, label=f'Área = {area_b:.4f}')
ax2.set_title(f'Área entre z = {z_b1} y z = {z_b2}')
ax2.legend()

plt.show()