import matplotlib.pyplot as plt

# Crecimiento poblacional (ejemplo ficticio)
años = [0, 1, 2, 3, 4, 5, 6]
poblacion = [100, 150, 225, 340, 510, 765, 1150]

plt.plot(años, poblacion, marker="o", linestyle="--", color="green")
plt.title("Crecimiento poblacional (simulación)")
plt.xlabel("Año")
plt.ylabel("Número de individuos")
plt.show()

# Ejercicio:
# 1. ¿El crecimiento es lineal o exponencial?
# 2. ¿Cómo se comportaría si hubiera un límite máximo de 2000?
