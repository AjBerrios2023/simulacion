import matplotlib.pyplot as plt

# Ingresos y egresos mensuales (USD)
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ingresos = [2000, 2500, 3000, 2800, 3500, 4000]
egresos = [1500, 1800, 2200, 2000, 2500, 2700]

plt.plot(meses, ingresos, label="Ingresos", marker="o")
plt.plot(meses, egresos, label="Egresos", marker="o")
plt.legend()
plt.title("Flujo de caja mensual")
plt.xlabel("Mes")
plt.ylabel("USD")
plt.show()

# Ejercicio:
# 1. ¿En qué mes hubo mayor ganancia neta?
# 2. ¿Qué pasa si en julio los egresos superan los ingresos?
