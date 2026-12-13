import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 200)
y = x ** 2

plt.plot(x, y, label="y = x²")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.title("MathLab — Hello World")
plt.xlabel("x")
plt.ylabel("y")

plt.grid(True)
plt.legend()
plt.show()