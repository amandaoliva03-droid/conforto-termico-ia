import matplotlib.pyplot as plt
import numpy as np

# Limites dos eixos
umidade = np.linspace(10, 100, 100)
temperatura = np.linspace(0, 45, 100)

plt.figure(figsize=(10,6))

# Regiões coloridas (aproximação do diagrama)
plt.fill_between([10,100], 35, 45, color="red", alpha=0.6, label="Muito Quente")
plt.fill_between([10,100], 0, 10, color="blue", alpha=0.6, label="Muito Frio")

plt.fill_betweenx([10,35], 10, 30, color="orange", alpha=0.6, label="Muito Seco")
plt.fill_betweenx([10,35], 80, 100, color="green", alpha=0.6, label="Muito Úmido")

# Zona de conforto
plt.fill_between([30,80], 20, 30, color="gray", alpha=0.5, label="Confortável")

# Configuração do gráfico
plt.xlim(10,100)
plt.ylim(0,45)

plt.xlabel("Umidade Relativa (%)")
plt.ylabel("Temperatura do Ar (°C)")
plt.title("Diagrama de Conforto Humano")

plt.legend()
plt.grid(True)

plt.show()