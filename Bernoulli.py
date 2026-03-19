import matplotlib.pyplot as plt
import math
import statistics as stats

# Parámetros
n = 5
p = 1/6
q = 5/6

def binomial_prob(n, k, p):
    # Cálculo manual: nCr * p^k * q^(n-k)
    comb = math.comb(n, k)
    return comb * (p**k) * (q**(n-k))

# i. Exactamente 2 veces
p_i = binomial_prob(n, 2, p)

# ii. Máximo 1 vez (P(X=0) + P(X=1))
p_ii = binomial_prob(n, 0, p) + binomial_prob(n, 1, p)

# iii. Al menos 2 veces (1 - P(X <= 1))
p_iii = 1 - p_ii

print("-" * 50)
print("PROBLEMA: 1. Determinar la probabilidad que de 5 lanzamientos de un dado No alterado aparezca 3"
+"i. 2 veces"
+"ii. Maximo 1 vez"
+"iii. Almenos 2 veces ")
print("-" * 50)
print(f"i.   Exactamente 2 veces: {p_i:.4f}")
print(f"ii.  Máximo 1 vez:       {p_ii:.4f}")
print(f"iii. Al menos 2 veces:   {p_iii:.4f}")
print("-" * 30)

# --- GRÁFICAS Y ESTADÍSTICA ---
valores_x = list(range(n + 1))
probabilidades = [binomial_prob(n, k, p) for k in valores_x]

# Uso de statistics para datos teóricos
media_esperada = n * p
varianza_esperada = n * p * q

plt.figure(figsize=(10, 6))
bars = plt.bar(valores_x, probabilidades, color='skyblue', edgecolor='black', alpha=0.7)

# Resaltar las zonas de las preguntas
bars[2].set_color('orange') # Caso i
plt.axvline(media_esperada, color='red', linestyle='--', label=f'Media (μ) = {media_esperada:.2f}')

plt.title('Distribución Binomial: Lanzamiento de dado 5 veces (Éxito = salir 3)')
plt.xlabel('Número de veces que sale el "3" (k)')
plt.ylabel('Probabilidad P(X=k)')
plt.xticks(valores_x)
plt.legend()
plt.grid(axis='y', alpha=0.3)

# Mostrar valores sobre las barras
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.01, round(yval, 4), ha='center')

plt.show()