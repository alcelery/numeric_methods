# Практическая работа: Задачи на отработку (2 задачи)

**Студент:** Кошина Александра Олеговна
**Дата:** 02.12.2026

---

## Задача 1. Сравнить скорость сходимости при разной степени доминирования

**Условие.** Даны три системы 3x3 с одной и той же правой частью и разными матрицами:

![Матрицы](./img/t1_matrixs.png)

1. Для каждой матрицы проверьте строгое диагональное преобладание (таблица: строка → |aii| → сумма остальных → доминирует ли).
2. Запустите jacobi на каждой системе с eps = 10^-10. Выведите число итераций и статус.
3. Постройте графики невязки для всех трёх систем на одном графике (три цвета,
легенда).
4. Объясните: как степень доминирования влияет на скорость сходимости? Оцените
для каждой матрицы через numpy.linalg.eigvals от Bj - I - D^-1A.
5. Сравните число итераций с теоретической оценкой: k~log(eps)/log(p).


### Скрипт:

``` python
# ── Задача 1 ───────────
def plot_three_systems(journals, labels):
    plt.figure(figsize=(8, 5))
    for journal, label in zip(journals, labels):
        iters = [r["iter"] for r in journal]
        residuals = [r["residual"] for r in journal]
        plt.semilogy(iters, residuals, 'o-', label=label, linewidth=2)
        
    plt.title("Сравнение скорости сходимости метода Якоби")
    plt.xlabel("Номер итерации")
    plt.ylabel(r"Невязка |Ax^{(k)} - b| (лог. шкала)")
    plt.grid(True, which="both", ls="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()

b = np.array([6, 25, -11], dtype=float)
x_exact = np.array([1.0, 2.0, -1.0]) 

matrices = {
    "A1 (сильное дом.)": np.array([
        [10, -1, 2],
        [-1, 11, -1],
        [2, -1, 10]
    ], dtype=float),
    
    "A2 (слабое дом.)": np.array([
        [5, -1, 2],
        [-1, 6, -1],
        [2, -1, 5]
    ], dtype=float),
    
    "A3 (нет дом.)": np.array([
        [3, -1, 2],
        [-1, 4, -1],
        [2, -1, 3]
    ], dtype=float)
}

journals_for_plot = []
labels_for_plot = []
table_data = []

print("\nСравнение скорости сходимости метода Якоби")

for name, A in matrices.items():
    print(f"\n{name}")
    
    is_dominated = True
    for i in range(len(A)):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        if diag <= off: is_dominated = False
        print(f"  строка {i+1}: |{A[i,i]:+.1f}| = {diag:.1f}, сумма остальных = {off:.1f}, {'OK' if diag > off else 'ПЛОХО'}")
    
    D_inv = np.linalg.inv(np.diag(np.diag(A)))
    Bj = np.eye(len(A)) - D_inv @ A
    rho = max(abs(np.linalg.eigvals(Bj)))
    
    x, journal, status = jacobi(A, b, eps=1e-10, max_iter=1000)
    iters = journal[-1]["iter"] if journal else 0
    
    if 0 < rho < 1:
        k_theor = int(np.ceil(np.log(1e-10) / np.log(rho)))
    else:
        k_theor = float('inf')
        
    print(f"\nСпектральный радиус rho(Bj) = {rho:.4f}")
    print(f"Статус: {status}")
    print(f"Итераций (фактически): {iters}")
    print(f"Теоретическая оценка: ~{k_theor}")
    
    dom_str = "Да" if is_dominated else "Нет"
    table_data.append((name, dom_str, iters, rho, k_theor, status))
    journals_for_plot.append(journal)
    labels_for_plot.append(name)


print("\nИтоговая таблица")
print(f"| {'Матрица':<18} | {'Доминир.':<10} | {'Итераций':<10} | {'rho(Bj)':<10} | {'Теор. оценка':<12} | {'Статус':<10} |")
print("-" * 85)
for row in table_data:
    name, dom, iters, rho, k_theor, status = row
    k_theor_str = f"~{k_theor}" if k_theor != float('inf') else "inf"
    print(f"| {name:<18} | {dom:<10} | {iters:<10} | {rho:<10.4f} | {k_theor_str:<12} | {status:<10} |")


print("\nВывод:")
print("Скорость сходимости метода Якоби напрямую зависит от спектрального")
print("радиуса матрицы перехода rho(Bj). Чем сильнее диагональное преобладание,")
print("тем меньше rho(Bj) и тем быстрее метод сходится (A1).")
print("При ослаблении преобладания rho(Bj) приближается к 1, и число итераций")
print("резко возрастает (A2). Если преобладания нет, метод может сходиться")
print("очень медленно или вовсе разойтись (A3).")

plot_three_systems(journals_for_plot, labels_for_plot)
```

### Таблица таблица «матрица → доминирование → итераций → p(Bj) → теоретическая оценка»:

![Таблица](./img/t1_table.png)

### График:

![График](./img/t1_graph.png)

### Вывод:

![Вывод](./img/t1_itog.png)

---

## Задача 2. Найти точку, где метод расходится

**Условие.** Рассмотрите семейство матриц 2х2:

![Матрицы](./img/t2_matrix.png)

Точное решение: x = (1/(1 + a), 1/(1 + a)) при a не равному -1.
1. Для a = 0.5, 0.8, 0.9, 0.99, 1.01, 1.1, 1.5 запустите jacobi с eps = 10^-10, max_iter = 200. Постройте таблицу: a → статус → число итераций → финальная невязка.
2. Найдите теоретическое значение a, при котором метод Якоби перестаёт сходиться. Подсказка: вычислите собственные значения матрицы итерации Bj = I - D^-1A как функцию a. При каком a появляется |lambda| >= 1?
3. Постройте график зависимости p(Bj) от a в диапазоне a Є [0< 2]. Отметьте точку p = 1.
4. Постройте график невязки для a = 0.99 и a = 1.01 на одном графике (log-масштаб). Убедитесь: в одном случае убывает, в другом — растёт.

### Скрипт:

``` python
# ── Задача 2 ───────────
alphas = [0.5, 0.8, 0.9, 0.99, 1.01, 1.1, 1.5]
b = np.array([1.0, 1.0])

print(f"| {'alpha':<7} | {'Статус':<12} | {'Итераций':<10} | {'Финальная невязка':<20} |")
print("-" * 80)

results = []

for alpha in alphas:
    A = np.array([[1.0, alpha], [alpha, 1.0]])
    
    x, journal, status = jacobi(A, b, eps=1e-10, max_iter=200)
    
    iters = journal[-1]["iter"] if journal else 0
    final_res = journal[-1]["residual"] if journal else np.linalg.norm(A @ x - b)
    
    print(f"| {alpha:<7.2f} | {status:<12} | {iters:<10} | {final_res:.3e} |")
    results.append((alpha, status, iters, final_res))


print("\nТеоритическое значение альфа (граница сходимости):")
print("Матрица перехода Bj = I - D^-1 A. Для данной A:")
print("D = diag(1, 1), D^-1 = I.")
print("Bj = I - A = [[0, -alpha], [-alpha, 0]]")
print("Собственные значения Bj: lambda_1 = alpha, lambda_2 = -alpha.")
print("Метод Якоби сходится, если rho(Bj) = max|lambda| < 1.")
print("Следовательно, метод сходится при |alpha| < 1 и расходится при |alpha| >= 1.")
print("Граница сходимости: alpha = 1 (и alpha = -1).")


alphas_range = np.linspace(0, 2, 200)
rhos = []
for alpha in alphas_range:
    A = np.array([[1.0, alpha], [alpha, 1.0]])
    D_inv = np.linalg.inv(np.diag(np.diag(A)))
    Bj = np.eye(2) - D_inv @ A
    rho = max(abs(np.linalg.eigvals(Bj)))
    rhos.append(rho)
plt.figure(figsize=(8, 5))
plt.plot(alphas_range, rhos, 'b-', linewidth=2, label=r'$\rho(B_J)$')
plt.title("Зависимость спектрального радиуса rho(B_J) от alpha")
plt.xlabel("alpha")
plt.ylabel("rho(B_J)")
plt.grid(True, alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()


A_conv = np.array([[1.0, 0.99], [0.99, 1.0]])
A_div = np.array([[1.0, 1.01], [1.01, 1.0]])
_, journal_conv, _ = jacobi(A_conv, b, eps=1e-10, max_iter=50)
_, journal_div, _ = jacobi(A_div, b, eps=1e-10, max_iter=50)

plt.figure(figsize=(8, 5))

iters_conv = [r["iter"] for r in journal_conv]
res_conv = [r["residual"] for r in journal_conv]
plt.semilogy(iters_conv, res_conv, 'g-o', label=r'$\alpha = 0.99$ (сходится)', linewidth=2)

iters_div = [r["iter"] for r in journal_div]
res_div = [r["residual"] for r in journal_div]
plt.semilogy(iters_div, res_div, 'r-s', label=r'$\alpha = 1.01$ (расходится)', linewidth=2)

plt.title("Сравнение невязок для сходящегося и расходящегося случаев")
plt.xlabel("Номер итерации")
plt.ylabel("Невязка |Ax^{(k)} - b| (лог. шкала)")
plt.grid(True, which="both", ls="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()

print("\nВывод:")
print("Метод Якоби имеет четкую границу сходимости, определяемую")
print("спектральным радиусом матрицы перехода rho(Bj).")
print("Если rho(Bj) < 1, невязка на каждой итерации уменьшается,")
print("и метод сходится к точному решению (как при alpha = 0.99).")
print("Если rho(Bj) >= 1, невязка не убывает (или растет), и метод")
print("расходится (как при alpha = 1.01). Теоретически для данной")
print("матрицы граница находится ровно при alpha = 1.")
```

### Таблица:

![Таблица](./img/t2_table.png)

### Графики:

![График](./img/t2_graph1.png)

![График](./img/t2_graph2.png)

### Вывод:

![Вывод](./img/t2_itog.png)