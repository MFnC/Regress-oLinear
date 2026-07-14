import numpy as np
import matplotlib.pyplot as plt

# 1. Dados originais do Exercício 3.9
peso_X = np.array([70, 63, 72, 60, 66, 70, 74, 65, 62, 67])
altura_Y = np.array([155, 150, 180, 135, 156, 168, 178, 160, 132, 145])

# 2. Ajustar a reta de regressão (Y em função de X: Y = a + bX)
# np.polyfit com grau 1 calcula os coeficientes da regressão linear simples
b, a = np.polyfit(peso_X, altura_Y, 1)

# 3. Gerar pontos para traçar a linha da reta
x_reta = np.linspace(min(peso_X) - 2, max(peso_X) + 2, 100)
y_reta = a + b * x_reta

# 4. Configurar e gerar o gráfico
plt.figure(figsize=(8, 6))

# Plota os pontos reais (em azul)
plt.scatter(peso_X, altura_Y, color='blue', label='Dados Originais (Estudantes)', zorder=5)

# Plota a reta de regressão (linha tracejada vermelha)
plt.plot(x_reta, y_reta, color='red', linestyle='--', label=f'Reta de Regressão: Y = {a:.2f} + {b:.3f}X')

# 5. Destacar a estimativa do item (b) onde Y = 168 cm -> X ≈ 70.73 kg
x_estimado = (168 - a) / b
plt.scatter(x_estimado, 168, color='green', marker='X', s=150, label=f'Estimativa: {x_estimado:.2f} kg para 168 cm', zorder=6)

# Customizações visuais
plt.title('Regressão Linear: Altura (Y) vs Peso (X)', fontsize=12, fontweight='bold')
plt.xlabel('Peso (kg)', fontsize=10)
plt.ylabel('Altura (cm)', fontsize=10)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper left')

# Mostrar o gráfico na tela
plt.tight_layout()
plt.show()
