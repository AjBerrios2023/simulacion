import matplotlib.pyplot as plt

# Evolución de usuarios en una app (ficticio)
tiempo = [1,2,3,4,5,6,7,8,9,10]
usuarios = [100,150,220,280,360,450,560,720,850,1000]

plt.plot(tiempo, usuarios, marker="o")
plt.title("Crecimiento de usuarios en el tiempo")
plt.xlabel("Mes")
plt.ylabel("Usuarios")
plt.show()
