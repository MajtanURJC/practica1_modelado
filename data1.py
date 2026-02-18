import numpy as np
import matplotlib.pyplot as plt

datos = np.loadtxt("p1_data_1.csv", delimiter=",", skiprows=1)

y_pos = datos[:, 1]
y_vel = datos[:, 2]

plt.figure(figsize=(8,5))
plt.plot(y_pos, y_vel, label='Velocidad en Y')
plt.xlabel('Posición Y [m]')
plt.ylabel('Velocidad Y [m/s]')
plt.title('Velocidad del Husky vs posición')
plt.grid(True)
plt.legend()
plt.show()



#https://realpython.com/ref/stdlib/csv/