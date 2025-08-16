import matplotlib.pyplot as plt

# Datos de ventas semanales
semanas = [1, 2, 3, 4, 5, 6, 7]
ventas = [50, 55, 60, 80, 120, 100, 130]

plt.bar(semanas, ventas, color="skyblue")
plt.title("Ventas semanales en una Tienda Online")
plt.xlabel("Semana")
plt.ylabel("Número de ventas")
plt.show()

# Ejercicio:
# 1. ¿Dónde ocurrió el mayor incremento?
# 2. ¿Qué pasaría si en la semana 8 las ventas bajan a 90?
