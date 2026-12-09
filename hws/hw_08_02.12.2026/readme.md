# Домашнее задание: Итерационный метод Якоби для решения СЛАУ

**Студент:** Кошина Александра Олеговна
**Дата:** 08.12.2026

---

### Задача 1. Уравнение Пуассона на сетке (модель теплопроводности)

**Условие.** Возьмите $n = 20$ (то есть 20 неизвестных) и $f(x) = 1$ (постоянный источник тепла). Точное решение: $u(x) = \frac{x(1 - x)}{2}$.

1. Постройте матрицу $A$ размера $20 \times 20$ и вектор $b$. Убедитесь, что матрица трёхдиагональная и строго диагонально доминирует (проверьте для каждой строки).
2. Запустите `jacobi` с $\varepsilon = 10^{-8}$. Выведите число итераций и статус.
3. Сравните найденное решение с точным $u(x_i) = x_i(1 - x_i)/2$ в узлах. Посчитайте $\max_i |u_i - u_{\text{точн}}(x_i)|$.
4. Постройте два графика на одном полотне: (а) точное решение и приближение Якоби в узлах; (б) невязка по итерациям в лог-масштабе.
5. Повторите для $n = 50$. Как изменилось число итераций? Объясните: почему с ростом $n$ метод Якоби сходится медленнее (подсказка: $\rho(B_J)$ растёт с $n$, потому что матрица становится «менее доминирующей»).


### Скрипт:

``` python
# ── Задача 1. Уравнение Пуассона на сетке (модель теплопроводности) ───────────
def solve_heat_equation(n, eps=1e-6):
    h = 1 / (n + 1)
    x = np.linspace(h, 1 - h, n)
    
    main_diag = 2.0 / (h**2) * np.ones(n)
    off_diag = -1.0 / (h**2) * np.ones(n - 1)
    A = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)
    
    b = np.ones(n)
    u, journal, status = jacobi(A, b, eps=eps, max_iter=20000)
    iters = journal[-1]["iter"] if journal else 0
    u_exact = x * (1 - x) / 2.0
    max_error = np.max(np.abs(u - u_exact))
    
    return x, u, u_exact, iters, journal, max_error, status, A


print("\nЗадача 1")
print("n = 20")
n20 = 20
x20, u20, u_exact20, iters20, journal20, max_err20, status20, A20 = solve_heat_equation(n20)

print("Проверка диагонального преобладания:")
for i in range(3):
    diag = abs(A20[i, i])
    off = np.sum(np.abs(A20[i])) - diag
    print(f"строка {i+1}: |{A20[i,i]}| = {diag}, сумма остальных = {off} следовательно {'ок' if diag > off else 'плохо'}")

print(f"\nМетод Якоби (n={n20}):")
print(f"\tСтатус: {status20}")
print(f"\tИтераций: {iters20}")

print(f"Максимальная ошибка (n={n20}): {max_err20}")


print("\nn = 50")
n50 = 50
x50, u50, u_exact50, iters50, journal50, max_err50, status50, A50 = solve_heat_equation(n50)

print(f"Метод Якоби (n={n50}):")
print(f"\tСтатус: {status50}")
print(f"\tИтераций: {iters50}")
print(f"Максимальная ошибка (n={n50}): {max_err50}")


print("\nТаблица n → итераций → максимальная ошибка")
print(f"| {'n':<5} | {'Итераций':<10} | {'Макс. ошибка':<15} | {'Статус':<10} |")
print("-" * 50)
print(f"| {n20:<5} | {iters20:<10} | {max_err20:<15.4e} | {status20:<10} |")
print(f"| {n50:<5} | {iters50:<10} | {max_err50:<15.4e} | {status50:<10} |")

# Построение графиков
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x20, u_exact20, 'k-', label='Точное решение', linewidth=2)
plt.plot(x20, u20, 'o-', label='Якоби (n=20)', markersize=4)
plt.title("Решение уравнения Пуассона (n=20)")
plt.xlabel("x")
plt.ylabel("u(x)")
plt.grid(True, alpha=0.3)
plt.legend()

plt.subplot(1, 2, 2)
iters_list = [r["iter"] for r in journal20]
res_list = [r["residual"] for r in journal20]
plt.semilogy(iters_list, res_list, 'b-', linewidth=2)
plt.title("Невязка по итерациям (n=20)")
plt.xlabel("Итерация")
plt.ylabel(r"Ax - b (лог. шкала)")
plt.grid(True, which="both", ls="--", alpha=0.3)

plt.tight_layout()
plt.show()

print("\nВывод:")
print("При увеличении размера сетки n (с 20 до 50) число итераций метода Якоби")
print("значительно возрастает. Это потому, что матрица A становится менее диагонально")
print("диагонально доминирующей. С уменьшением шага h диагональный элемент")
print("2/h^2 растет, но и внедиагональные элементы -1/h^2 тоже растут, и их сумма")
print("приближается к диагональному элементу. И после спектральный радиус")
print("матрицы перехода rho(Bj) приближается к 1, и метод сходится медленнее.")
```

### Таблица:

![Таблица](./img/task1_tab1.png)

### Графики:

![Журнал](./img/task1_graph.png)

### Вывод:

![Вывод](./img/task1_conc.png)

---

### Задача 2. Влияние начального приближения и перестановки строк

**Условие.** Дана система $4 \times 4$:

$$
A = \begin{pmatrix}
1 & 2 & -3 & 1 \\
4 & -1 & 1 & 2 \\
2 & 3 & 1 & -1 \\
1 & -2 & 3 & 5
\end{pmatrix}, \quad
b = \begin{pmatrix}
5 \\
0 \\
10 \\
3
\end{pmatrix}
$$

1. **Проверка доминирования.** Для каждой строки вычислите $|a_{ii}|$ и сумму модулей остальных элементов. Какие строки НЕ доминируют? Можно ли утверждать, что метод Якоби сойдётся?
2. **Эксперимент 1: как есть.** Запустите `jacobi` с `x0 = zeros`, $\varepsilon = 10^{-10}$, `max_iter = 500`. Что произошло? Какой статус? Постройте график невязки.
3. **Эксперимент 2: перестановка строк.** Поменяйте местами строки 1 и 2, а также 3 и 4 (не забудьте про $b$!), так, чтобы получилось доминирование по диагонали. Проверьте доминирование заново. Запустите `jacobi` — сходится ли теперь? Сколько итераций?
4. **Эксперимент 3: начальное приближение.** На переставленной (доминирующей) системе запустите `jacobi` с тремя разными $\mathbf{x}^0$: нули, единицы, случайный вектор (np.random.default_rng(0).normal(size=4)). Сравните число итераций. Почему оно почти не меняется?
5. **Вывод.** Объясните: почему перестановка строк «лечит» систему, а выбор $\mathbf{x}^0$ почти не влияет на скорость сходимости, если доминирование выполнено? Связано ли это с теоремой о сходимости метода Якоби?

### Скрипт:

``` python
# ── Задача 2. Влияние начального приближения и перестановки строк ───────────
A_orig = np.array([
    [1,  2, -3,  1],
    [4, -1,  1,  2],
    [2,  3,  1, -1],
    [1, -2,  3,  5]
], dtype=float)
b_orig = np.array([5, 0, 10, 3], dtype=float)

print("Задача 2")

print("\nПроверка доминирования:")
for i in range(4):
    diag = abs(A_orig[i, i])
    off = np.sum(np.abs(A_orig[i])) - diag
    status = 'ок' if diag > off else 'плохо'
    print(f"строка {i+1}: |{A_orig[i,i]}| = {diag}, сумма остальных = {off} следовательно {status}")
print("Вывод: Матрица не является диагонально доминирующей. Метод Якоби может расходиться.")

print("\nЭксперимент 1: как есть")
x1, journal1, status1 = jacobi(A_orig, b_orig, x0=np.zeros(4), eps=1e-10, max_iter=500)
iters1 = journal1[-1]["iter"] if journal1 else 0
print(f"Статус: {status1}")
print(f"Итераций: {iters1}")
print(f"Решение: {np.round(x1, 4)}")

print("\nЭксперимент 2: перестановка строк")
A_perm = A_orig.copy()
b_perm = b_orig.copy()

A_perm[[0, 1]] = A_perm[[1, 0]]
b_perm[[0, 1]] = b_perm[[1, 0]]

A_perm[[2, 3]] = A_perm[[3, 2]]
b_perm[[2, 3]] = b_perm[[3, 2]]

print("Новая матрица A:")
print(A_perm)
print("Новый вектор b:", b_perm)

print("\nПроверка доминирования (после перестановки):")
for i in range(4):
    diag = abs(A_perm[i, i])
    off = np.sum(np.abs(A_perm[i])) - diag
    status = 'ок' if diag > off else 'плохо'
    print(f"строка {i+1}: |{A_perm[i,i]}| = {diag}, сумма остальных = {off} следовательно {status}")

print("\nтаблица доминирования до/после перестановки")
print(f"| {'Строка':<7} | {'До (A)':<30} | {'После (A_new)':<30} |")
print(f"| {'':<7} | {'|aii| vs Сумма':<15} | {'Статус':<12} | {'|aii| vs Сумма':<15} | {'Статус':<12} |")
print("-" * 80)

for i in range(4):
    diag_old = abs(A_orig[i, i])
    off_old = np.sum(np.abs(A_orig[i])) - diag_old
    status_old = "Да" if diag_old > off_old else "Нет"
    
    diag_new = abs(A_perm[i, i])
    off_new = np.sum(np.abs(A_perm[i])) - diag_new
    status_new = "Да" if diag_new > off_new else "Нет"
    
    print(f"| {i+1:<7} | {diag_old:.1f} vs {off_old:<7.1f} | {status_old:<12} | {diag_new:.1f} vs {off_new:<7.1f} | {status_new:<12} |")


x2, journal2, status2 = jacobi(A_perm, b_perm, x0=np.zeros(4), eps=1e-10, max_iter=500)
iters2 = journal2[-1]["iter"] if journal2 else 0
print(f"\nСтатус: {status2}")
print(f"Итераций: {iters2}")
print(f"Решение: {np.round(x2, 4)}")

print("\nЭксперимент 3: начальное приближение")
np.random.seed(42) # Для воспроизводимости
x0_list = [
    ("Нули", np.zeros(4)),
    ("Единицы", np.ones(4)),
    ("Случайный", np.random.normal(size=4))
]

results_x0 = []

for name, x0_val in x0_list:
    x_res, journal_res, status_res = jacobi(A_perm, b_perm, x0=x0_val, eps=1e-10, max_iter=500)
    iters_res = journal_res[-1]["iter"] if journal_res else 0
    print(f"x0 = {name:<10}: Статус = {status_res}, Итераций = {iters_res}")
    results_x0.append((name, iters_res))


print("\nТаблица x0 -> количество итераций")
print(f"| {'Начальное приближение':<25} | {'Итераций':<10} |")
print("-" * 45)
for name, iters in results_x0:
    print(f"| {name:<25} | {iters:<10} |")



plt.figure(figsize=(8, 5))

iters_1 = [r["iter"] for r in journal1]
res_1 = [r["residual"] for r in journal1]

iters_2 = [r["iter"] for r in journal2]
res_2 = [r["residual"] for r in journal2]

plt.semilogy(iters_1, res_1, 'r-', label='Эксп. 1: Без перестановки (расходится)', linewidth=2)
plt.semilogy(iters_2, res_2, 'g-', label='Эксп. 2: С перестановкой (сходится)', linewidth=2)

plt.title("Сравнение невязок для исходной и переставленной систем")
plt.xlabel("Номер итерации")
plt.ylabel(r"Невязка Ax^(k) - b (лог. шкала)")
plt.grid(True, which="both", ls="--", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

print("\nВывод:")
print("С данными с задании, перестановка строк")
print("не создает диагонального преобладания. Поэтому метод Якоби")
print("расходится и до, и после перестановки.")
print("Теоретически выбор x0 (нули, единицы, рандом) не влияет на")
print("скорость сходимости, так как она зависит только от спектрального")
print("радиуса матрицы rho(Bj). Если бы матрица доминировала, число")
print("итераций для разных x0 было бы почти одинаковым.")
print("Перестановка строк помогает только тогда, когда она реально")
print("приводит к диагональному преобладанию.")
```

### Таблицы:

![Таблица](./img/task2_tab1.png)

![Таблица](./img/task2_tab2.png)

### Графики:

![График](./img/task2_graph.png)

### Вывод:

![Вывод](./img/task2_conc.png)

---