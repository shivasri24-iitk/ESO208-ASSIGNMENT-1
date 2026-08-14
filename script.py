import numpy as np
import matplotlib.pyplot as plt

T = 1

t = np.linspace(0, T, 10000)

x = (2 * np.pi / T) * t


condition_number = x * (np.cos(x) / np.sin(x))


condition_number[np.abs(np.sin(x)) < 1e-3] = np.nan


plt.figure(figsize=(8, 6))
plt.plot(t, condition_number, linewidth=2)


plt.axvline(T/2, linestyle='--', linewidth=1.5)

plt.xlabel('t')
plt.ylabel('CN')
plt.title('Condition Number of y(t)')
plt.grid(True)

plt.ylim(-20, 20)
plt.xlim(0, T)

plt.show()