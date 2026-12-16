import numpy as np
import matplotlib.pyplot as plt

# ── Линейная интерполяция ──────────────────────────────────
def linear_interp(x_nodes, y_nodes, x):
    """
    Кусочно-линейная интерполяция.
    Ищет отрезок [x_i, x_{i+1}], содержащий x, и вычисляет y на прямой.
    """
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")

# ── Полином Лагранжа ───────────────────────────────────────
def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result



# # ── Задача 1. Восстановить значение по таблице ────────────────────────
# print("Задача 1")
# x_table = np.array([0, 1, 2, 3, 4])
# y_table = np.exp(x_table)
# print("Таблица:")
# print("x:", x_table)
# print("y:", np.round(y_table, 4))

# x_test = np.array([0.5, 1.5, 2.5, 3.5])
# print("\nВосстановленные значения:")
# print(f"{'x':>6} | {'exp(x)':>10} | {'линейно':>10} | {'Лагранж':>10} | {'ошибка лин':>12} | {'ошибка Лагр':>12}")
# print("-" * 75)
# for x in x_test:
#     true_val = np.exp(x) # «эталон»
#     lin = linear_interp(x_table, y_table, x)
#     lag = lagrange(x_table, y_table, x)
#     err_lin = abs(lin - true_val)
#     err_lag = abs(lag - true_val)
#     print(f"{x:>6.2f} | {true_val:>10.6f} | {lin:>10.6f} | {lag:>10.6f} | "
#     f"{err_lin:>12.2e} | {err_lag:>12.2e}")

# x_dense = np.linspace(x_table[0], x_table[-1], 300)
# y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
# y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])
# plt.figure(figsize=(10, 6))
# plt.plot(x_dense, np.exp(x_dense), 'k--', lw=1, label='exp(x) — истина')
# plt.plot(x_dense, y_linear, 'b-', lw=2, label='линейная интерполяция')
# plt.plot(x_dense, y_lagrange, 'r-', lw=1.5, label='полином Лагранжа')
# plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы таблицы')
# plt.axhline(0, color='gray', lw=0.5)
# plt.grid(True, alpha=0.3)
# plt.legend()
# plt.title('Интерполяция табличных данных')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.tight_layout()
# plt.show()

# print("\nВывод:")
# print("Полином Лагранжа точнее линейной интерполяции, у него ошибка")
# print("от 0.018 до 0.297, а у линейной от 0.21 до 4.23.")
# print("Рост ошибки линейного метода с 0.21 до 4.23 подтверждает оценку O(h^2) при h=1.")
# print("У Лагранжа ошибка тоже заметна из-за 4-й степени полинома, но он все равно точнее.")





# # ── Задача 2. Феномен Рунге ────────────────────────
# print("Задача 2")

# def f(x):
#     return 1 / (1 + 25 * x**2)

# a, b = -1, 1
# x_dense = np.linspace(a, b, 500)
# y_dense_true = f(x_dense)

# n_values = [4, 8, 12, 16]
# errors = []

# print("\nТаблица максимальных ошибок:")
# print(f"{'n':>4} | {'Узлов':>6} | {'Максимальная ошибка':>20}")
# print("-" * 40)

# fig, axes = plt.subplots(2, 2, figsize=(14, 10))
# axes = axes.flatten()

# for idx, n in enumerate(n_values):
#     x_nodes = np.linspace(a, b, n + 1)
#     y_nodes = f(x_nodes)

#     y_interp = np.array([lagrange(x_nodes, y_nodes, x) for x in x_dense])

#     err = np.max(np.abs(y_interp - y_dense_true))
#     errors.append(err)
#     print(f"{n:>4} | {n + 1:>6} | {err:>20.6f}")

#     ax = axes[idx]
#     ax.plot(x_dense, y_dense_true, 'k--', lw=1, label='f(x) — истина')
#     ax.plot(x_dense, y_interp, 'r-', lw=1.5, label=f'Лагранж (n={n})')
#     ax.plot(x_nodes, y_nodes, 'ko', markersize=5, label='узлы')
#     ax.set_title(f'n = {n} (узлов: {n + 1})')
#     ax.set_ylim(-0.5, 1.5)
#     ax.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()

# print("\nВывод:")
# print("С ростом n максимальная ошибка резко увеличивается. Она от 0.438 при n=4")
# print("возрастает до 14.387 при n=16, что противоречит ожиданию, что при большем")
# print("количестве узлов будет точнее. Это феномен Рунге. Для равномерной сетки полином")
# print("высокой степени раскачивается у краев отрезка [-1, 1], и ошибка растет вместе с n.")