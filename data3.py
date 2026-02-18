import numpy as np
import matplotlib.pyplot as plt

datos1 = np.loadtxt("p1_data_1.csv", delimiter=",", skiprows=1)
datos2 = np.loadtxt("p1_data_2.csv", delimiter=",", skiprows=1)
datos3 = np.loadtxt("p1_data_3.csv", delimiter=",", skiprows=1)

y_pos_1 = datos1[:, 1]
y_vel_1 = datos1[:, 2]
y_pos_2 = datos2[:, 1]
y_vel_2 = datos2[:, 2]
y_pos_3 = datos3[:, 1]
y_vel_3 = datos3[:, 2]


plt.figure(figsize=(8,5))
plt.xlabel('Y position [m]')
plt.ylabel('Y speed [m/s]')
plt.title('Velocidad del Husky vs posición')
plt.grid(True)
plt.plot(y_pos_1, y_vel_1, label="Without friction")
plt.plot(y_pos_2, y_vel_2, label="With friction")
plt.plot(y_pos_3, y_vel_3, label="With friction and inertial")
plt.legend()
plt.show()



#https://realpython.com/ref/stdlib/csv/