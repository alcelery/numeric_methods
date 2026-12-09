import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    """
    Метод Якоби для решения Ax = b.
    Возвращает: (x, journal, status)
    x — найденное приближение
    journal — список записей {iter, residual, step}
    status — 'ok' | 'max_iter' | 'diverged'
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)
    
    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")
    journal = []
    prev_residual = None
    
    for k in range(1, max_iter + 1):
        # ── Итерация Якоби ──────────────────────────────────
        x_new = (b - A @ x + diag * x) / diag
        # ── Контрольные величины ────────────────────────────
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        journal.append({
            "iter": k,
            "residual": residual,
            "step": step,
        })
        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")
        # ── Проверка расходимости ───────────────────────────
        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        # ── Условия остановки ───────────────────────────────
        if step < eps or residual < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"





# # ── Задача 1. Уравнение Пуассона на сетке (модель теплопроводности) ───────────
# def solve_heat_equation(n, eps=1e-6):
#     h = 1 / (n + 1)
#     x = np.linspace(h, 1 - h, n)
    
#     main_diag = 2.0 / (h**2) * np.ones(n)
#     off_diag = -1.0 / (h**2) * np.ones(n - 1)
#     A = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)
    
#     b = np.ones(n)
#     u, journal, status = jacobi(A, b, eps=eps, max_iter=20000)
#     iters = journal[-1]["iter"] if journal else 0
#     u_exact = x * (1 - x) / 2.0
#     max_error = np.max(np.abs(u - u_exact))
    
#     return x, u, u_exact, iters, journal, max_error, status, A


# print("\nЗадача 1")
# print("n = 20")
# n20 = 20
# x20, u20, u_exact20, iters20, journal20, max_err20, status20, A20 = solve_heat_equation(n20)

# print("Проверка диагонального преобладания:")
# for i in range(3):
#     diag = abs(A20[i, i])
#     off = np.sum(np.abs(A20[i])) - diag
#     print(f"строка {i+1}: |{A20[i,i]}| = {diag}, сумма остальных = {off} следовательно {'ок' if diag > off else 'плохо'}")

# print(f"\nМетод Якоби (n={n20}):")
# print(f"\tСтатус: {status20}")
# print(f"\tИтераций: {iters20}")

# print(f"Максимальная ошибка (n={n20}): {max_err20}")


# print("\nn = 50")
# n50 = 50
# x50, u50, u_exact50, iters50, journal50, max_err50, status50, A50 = solve_heat_equation(n50)

# print(f"Метод Якоби (n={n50}):")
# print(f"\tСтатус: {status50}")
# print(f"\tИтераций: {iters50}")
# print(f"Максимальная ошибка (n={n50}): {max_err50}")


# print("\nТаблица n → итераций → максимальная ошибка")
# print(f"| {'n':<5} | {'Итераций':<10} | {'Макс. ошибка':<15} | {'Статус':<10} |")
# print("-" * 50)
# print(f"| {n20:<5} | {iters20:<10} | {max_err20:<15.4e} | {status20:<10} |")
# print(f"| {n50:<5} | {iters50:<10} | {max_err50:<15.4e} | {status50:<10} |")

# # Построение графиков
# plt.figure(figsize=(12, 5))

# plt.subplot(1, 2, 1)
# plt.plot(x20, u_exact20, 'k-', label='Точное решение', linewidth=2)
# plt.plot(x20, u20, 'o-', label='Якоби (n=20)', markersize=4)
# plt.title("Решение уравнения Пуассона (n=20)")
# plt.xlabel("x")
# plt.ylabel("u(x)")
# plt.grid(True, alpha=0.3)
# plt.legend()

# plt.subplot(1, 2, 2)
# iters_list = [r["iter"] for r in journal20]
# res_list = [r["residual"] for r in journal20]
# plt.semilogy(iters_list, res_list, 'b-', linewidth=2)
# plt.title("Невязка по итерациям (n=20)")
# plt.xlabel("Итерация")
# plt.ylabel(r"Ax - b (лог. шкала)")
# plt.grid(True, which="both", ls="--", alpha=0.3)

# plt.tight_layout()
# plt.show()

# print("\nВывод:")
# print("При увеличении размера сетки n (с 20 до 50) число итераций метода Якоби")
# print("значительно возрастает. Это потому, что матрица A становится менее диагонально")
# print("диагонально доминирующей. С уменьшением шага h диагональный элемент")
# print("2/h^2 растет, но и внедиагональные элементы -1/h^2 тоже растут, и их сумма")
# print("приближается к диагональному элементу. И после спектральный радиус")
# print("матрицы перехода rho(Bj) приближается к 1, и метод сходится медленнее.")







# # ── Задача 2. Влияние начального приближения и перестановки строк ───────────
# A_orig = np.array([
#     [1,  2, -3,  1],
#     [4, -1,  1,  2],
#     [2,  3,  1, -1],
#     [1, -2,  3,  5]
# ], dtype=float)
# b_orig = np.array([5, 0, 10, 3], dtype=float)

# print("Задача 2")

# print("\nПроверка доминирования:")
# for i in range(4):
#     diag = abs(A_orig[i, i])
#     off = np.sum(np.abs(A_orig[i])) - diag
#     status = 'ок' if diag > off else 'плохо'
#     print(f"строка {i+1}: |{A_orig[i,i]}| = {diag}, сумма остальных = {off} следовательно {status}")
# print("Вывод: Матрица не является диагонально доминирующей. Метод Якоби может расходиться.")

# print("\nЭксперимент 1: как есть")
# x1, journal1, status1 = jacobi(A_orig, b_orig, x0=np.zeros(4), eps=1e-10, max_iter=500)
# iters1 = journal1[-1]["iter"] if journal1 else 0
# print(f"Статус: {status1}")
# print(f"Итераций: {iters1}")
# print(f"Решение: {np.round(x1, 4)}")

# print("\nЭксперимент 2: перестановка строк")
# A_perm = A_orig.copy()
# b_perm = b_orig.copy()

# A_perm[[0, 1]] = A_perm[[1, 0]]
# b_perm[[0, 1]] = b_perm[[1, 0]]

# A_perm[[2, 3]] = A_perm[[3, 2]]
# b_perm[[2, 3]] = b_perm[[3, 2]]

# print("Новая матрица A:")
# print(A_perm)
# print("Новый вектор b:", b_perm)

# print("\nПроверка доминирования (после перестановки):")
# for i in range(4):
#     diag = abs(A_perm[i, i])
#     off = np.sum(np.abs(A_perm[i])) - diag
#     status = 'ок' if diag > off else 'плохо'
#     print(f"строка {i+1}: |{A_perm[i,i]}| = {diag}, сумма остальных = {off} следовательно {status}")

# print("\nтаблица доминирования до/после перестановки")
# print(f"| {'Строка':<7} | {'До (A)':<30} | {'После (A_new)':<30} |")
# print(f"| {'':<7} | {'|aii| vs Сумма':<15} | {'Статус':<12} | {'|aii| vs Сумма':<15} | {'Статус':<12} |")
# print("-" * 80)

# for i in range(4):
#     diag_old = abs(A_orig[i, i])
#     off_old = np.sum(np.abs(A_orig[i])) - diag_old
#     status_old = "Да" if diag_old > off_old else "Нет"
    
#     diag_new = abs(A_perm[i, i])
#     off_new = np.sum(np.abs(A_perm[i])) - diag_new
#     status_new = "Да" if diag_new > off_new else "Нет"
    
#     print(f"| {i+1:<7} | {diag_old:.1f} vs {off_old:<7.1f} | {status_old:<12} | {diag_new:.1f} vs {off_new:<7.1f} | {status_new:<12} |")


# x2, journal2, status2 = jacobi(A_perm, b_perm, x0=np.zeros(4), eps=1e-10, max_iter=500)
# iters2 = journal2[-1]["iter"] if journal2 else 0
# print(f"\nСтатус: {status2}")
# print(f"Итераций: {iters2}")
# print(f"Решение: {np.round(x2, 4)}")

# print("\nЭксперимент 3: начальное приближение")
# np.random.seed(42) # Для воспроизводимости
# x0_list = [
#     ("Нули", np.zeros(4)),
#     ("Единицы", np.ones(4)),
#     ("Случайный", np.random.normal(size=4))
# ]

# results_x0 = []

# for name, x0_val in x0_list:
#     x_res, journal_res, status_res = jacobi(A_perm, b_perm, x0=x0_val, eps=1e-10, max_iter=500)
#     iters_res = journal_res[-1]["iter"] if journal_res else 0
#     print(f"x0 = {name:<10}: Статус = {status_res}, Итераций = {iters_res}")
#     results_x0.append((name, iters_res))


# print("\nТаблица x0 -> количество итераций")
# print(f"| {'Начальное приближение':<25} | {'Итераций':<10} |")
# print("-" * 45)
# for name, iters in results_x0:
#     print(f"| {name:<25} | {iters:<10} |")



# plt.figure(figsize=(8, 5))

# iters_1 = [r["iter"] for r in journal1]
# res_1 = [r["residual"] for r in journal1]

# iters_2 = [r["iter"] for r in journal2]
# res_2 = [r["residual"] for r in journal2]

# plt.semilogy(iters_1, res_1, 'r-', label='Эксп. 1: Без перестановки (расходится)', linewidth=2)
# plt.semilogy(iters_2, res_2, 'g-', label='Эксп. 2: С перестановкой (сходится)', linewidth=2)

# plt.title("Сравнение невязок для исходной и переставленной систем")
# plt.xlabel("Номер итерации")
# plt.ylabel(r"Невязка Ax^(k) - b (лог. шкала)")
# plt.grid(True, which="both", ls="--", alpha=0.3)
# plt.legend()
# plt.tight_layout()
# plt.show()

# print("\nВывод:")
# print("С данными с задании, перестановка строк")
# print("не создает диагонального преобладания. Поэтому метод Якоби")
# print("расходится и до, и после перестановки.")
# print("Теоретически выбор x0 (нули, единицы, рандом) не влияет на")
# print("скорость сходимости, так как она зависит только от спектрального")
# print("радиуса матрицы rho(Bj). Если бы матрица доминировала, число")
# print("итераций для разных x0 было бы почти одинаковым.")
# print("Перестановка строк помогает только тогда, когда она реально")
# print("приводит к диагональному преобладанию.")