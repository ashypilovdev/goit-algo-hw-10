import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt

# 1. Визначення функції та меж інтегрування
def f(x):
    return x ** 2

a = 0  # Нижня межа
b = 2  # Верхня межа

# 2. Параметри методу Монте-Карло
N = 100_000  # Кількість випадкових точок
y_min = 0
y_max = f(b)  # Максимум функції на відрізку [0, 2] дорівнює 4

# Генерація випадкових точок
x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(y_min, y_max, N)

# Перевірка, які точки знаходяться під кривою
points_under_curve = y_rand < f(x_rand)
M = np.sum(points_under_curve)  # Кількість точок під кривою

# Обчислення площі прямокутника та інтеграла Монте-Карло
rect_area = (b - a) * (y_max - y_min)
mc_integral = rect_area * (M / N)

# 3. Обчислення за допомогою SciPy quad
quad_integral, quad_error = spi.quad(f, a, b)

# 4. Виведення результатів
print(f"Результат Монте-Карло (N={N}): {mc_integral:.5f}")
print(f"Результат SciPy quad:           {quad_integral:.5f}")
print(f"Абсолютна похибка Монте-Карло:  {abs(mc_integral - quad_integral):.5f}")

# 5. Візуалізація точок (опціонально)
plt.figure(figsize=(8, 6))
x_plot = np.linspace(a - 0.5, b + 0.5, 400)
plt.plot(x_plot, f(x_plot), 'r', linewidth=2, label='$f(x) = x^2$')
plt.scatter(x_rand[points_under_curve], y_rand[points_under_curve], color='green', s=1, alpha=0.2, label='Точки під кривою')
plt.scatter(x_rand[~points_under_curve], y_rand[~points_under_curve], color='blue', s=1, alpha=0.2, label='Точки над кривою')
plt.axvline(x=a, color='gray', linestyle='--')
plt.axvline(x=b, color='gray', linestyle='--')
plt.title(f'Обчислення інтеграла методом Монте-Карло (N={N})')
plt.legend()
plt.grid()
plt.show()
