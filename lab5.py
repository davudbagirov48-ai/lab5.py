# Лабораторна робота №5
# Варіант 2 — Розв’язання систем нелінійних рівнянь
# Автор: Багіров Давуд, група 2-8
# Мета: Розв’язати систему нелінійних рівнянь методом простої ітерації
# та перевірити результат за допомогою scipy.optimize.root

import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize
import math

def plot_equations():
    x_min, x_max = -1, 2
    y_min, y_max = -3, 1

    x, y = np.meshgrid(np.arange(x_min, x_max, 0.01),
                       np.arange(y_min, y_max, 0.01))

    eq1 = 3 * x - np.cos(y) - 0.9
    eq2 = np.sin(x - 0.6) - y - 1.6

    plt.figure(figsize=(8, 8))
    plt.contour(x, y, eq1, levels=[0], colors='red', linewidths=2)
    plt.contour(x, y, eq2, levels=[0], colors='blue', linewidths=2)
    plt.title("Графічне відокремлення коренів системи")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.legend(["3x - cos(y) = 0.9", "sin(x - 0.6) - y = 1.6"], loc="best")
    plt.show()


def f1(y):
    """x як функція від y"""
    return (math.cos(y) + 0.9) / 3


def f2(x):
    """y як функція від x"""
    return math.sin(x - 0.6) - 1.6


def simple_iteration(x0, y0, eps=1e-4, max_iter=1000):
    """Метод простої ітерації для системи"""
    xn, yn = x0, y0
    for n in range(max_iter):
        xn1 = f1(yn)
        yn1 = f2(xn)
        if abs(xn1 - xn) < eps and abs(yn1 - yn) < eps:
            return xn1, yn1, n + 1
        xn, yn = xn1, yn1
    raise ValueError("Метод не збігся — змініть початкові наближення")


def system(vars):
    x, y = vars
    return [
        3 * x - np.cos(y) - 0.9,
        np.sin(x - 0.6) - y - 1.6
    ]

if __name__ == "__main__":
    print("Лабораторна робота №5 — Метод простої ітерації (варіант 2)")
    print("Рівняння системи:\n 3x - cos(y) = 0.9\n sin(x - 0.6) - y = 1.6\n")

    plot_equations()

    x0, y0 = 0.15, -2.1


    x_sol, y_sol, n_iter = simple_iteration(x0, y0)
    print(f"Метод простої ітерації:")
    print(f"x = {x_sol:.5f}, y = {y_sol:.5f}")
    print(f"Кількість ітерацій: {n_iter}")

    
    res = optimize.root(system, [x_sol, y_sol], method='hybr')
    print("\nПеревірка за допомогою scipy.optimize.root:")
    print(f"x = {res.x[0]:.5f}, y = {res.x[1]:.5f}")

   
    x_min, x_max = -1, 2
    y_min, y_max = -3, 1
    x, y = np.meshgrid(np.arange(x_min, x_max, 0.01),
                       np.arange(y_min, y_max, 0.01))
    eq1 = 3 * x - np.cos(y) - 0.9
    eq2 = np.sin(x - 0.6) - y - 1.6

    plt.figure(figsize=(8, 8))
    plt.contour(x, y, eq1, levels=[0], colors='red')
    plt.contour(x, y, eq2, levels=[0], colors='blue')
    plt.scatter(x_sol, y_sol, color='green', s=80, label='Розв’язок')
    plt.title("Розв’язок системи нелінійних рівнянь")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.show()

    print("\nВисновок: отримані значення x та y збігаються з результатами бібліотечного методу.")
