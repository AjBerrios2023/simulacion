import matplotlib.pyplot as plt

# Datos de temperatura diaria en una ciudad (°C)
dias = list(range(1, 11))
temperatura = [30, 31, 29, 32, 33, 34, 32, 31, 30, 29]

plt.plot(dias, temperatura, marker="o", color="orange")
plt.title("Evolución de la temperatura diaria")
plt.xlabel("Día")
plt.ylabel("Temperatura (°C)")
plt.show()

# Ejercicio:
# 1. ¿Es un sistema estable o inestable?
# 2. ¿Podemos predecir el día 11?
