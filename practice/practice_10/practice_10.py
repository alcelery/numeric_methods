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


def plot_convergence(journal, x_exact=None, A=None, b=None):
    """Строит графики невязки и шага по итерациям."""
    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    steps = [r["step"] for r in journal]

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].semilogy(iters, residuals, 'o-', color='steelblue', lw=2)
    axes[0].set_xlabel("Итерация")
    axes[0].set_ylabel(r"$\|Ax^{(k)} - b\|$")
    axes[0].set_title("Невязка")
    axes[0].grid(True, alpha=0.3)
    axes[1].semilogy(iters, steps, 's-', color='crimson', lw=2)
    axes[1].set_xlabel("Итерация")
    axes[1].set_ylabel(r"$\|x^{(k+1)} - x^{(k)}\|$")
    axes[1].set_title("Шаг")
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


# # ── Пример: диагонально доминирующая система 4×4 ───────────
# A = np.array([
#     [ 10, -1, 2, 0],
#     [ -1, 11, -1, 3],
#     [ 2, -1, 10, -1],
#     [ 0, 3, -1, 8],
# ], dtype=float)
# b = np.array([6, 25, -11, 15], dtype=float)

# # Точное решение (известно заранее): x = [1, 2, -1, 1]
# x_exact = np.array([1.0, 2.0, -1.0, 1.0])
# print("Матрица A:")
# print(A)
# print("\nПроверка диагонального преобладания:")
# for i in range(len(A)):
#     diag = abs(A[i, i])
#     off = np.sum(np.abs(A[i])) - diag
#     print(f" строка {i+1}: |{A[i,i]:+.1f}| = {diag:.1f}, "
#         f"сумма остальных = {off:.1f}, "
#         f"{'OK' if diag > off else 'ПЛОХО'}")

# # ── Запуск ─────────────────────────────────────────────────
# x, journal, status = jacobi(A, b, eps=1e-10, max_iter=1000)
# print(f"\nСтатус: {status}")
# print(f"Итераций: {len(journal)}")
# print(f"Решение: {np.round(x, 10)}")
# print(f"Точное: {x_exact}")
# print(f"Ошибка: {np.linalg.norm(x - x_exact):.3e}")
# print(f"Невязка: {np.linalg.norm(A @ x - b):.3e}")

# # ── Проверка через NumPy ───────────────────────────────────
# x_np = np.linalg.solve(A, b)
# print(f"NumPy: {np.round(x_np, 10)}")
# print(f"Совпадает: {np.allclose(x, x_np, atol=1e-8)}")

# # ── График ─────────────────────────────────────────────────
# plot_convergence(journal)


# ── Задача 1 ───────────
# def plot_three_systems(journals, labels):
#     plt.figure(figsize=(8, 5))
#     for journal, label in zip(journals, labels):
#         iters = [r["iter"] for r in journal]
#         residuals = [r["residual"] for r in journal]
#         plt.semilogy(iters, residuals, 'o-', label=label, linewidth=2)
        
#     plt.title("Сравнение скорости сходимости метода Якоби")
#     plt.xlabel("Номер итерации")
#     plt.ylabel(r"Невязка |Ax^{(k)} - b| (лог. шкала)")
#     plt.grid(True, which="both", ls="--", alpha=0.6)
#     plt.legend()
#     plt.tight_layout()
#     plt.show()

# b = np.array([6, 25, -11], dtype=float)
# x_exact = np.array([1.0, 2.0, -1.0]) 

# matrices = {
#     "A1 (сильное дом.)": np.array([
#         [10, -1, 2],
#         [-1, 11, -1],
#         [2, -1, 10]
#     ], dtype=float),
    
#     "A2 (слабое дом.)": np.array([
#         [5, -1, 2],
#         [-1, 6, -1],
#         [2, -1, 5]
#     ], dtype=float),
    
#     "A3 (нет дом.)": np.array([
#         [3, -1, 2],
#         [-1, 4, -1],
#         [2, -1, 3]
#     ], dtype=float)
# }

# journals_for_plot = []
# labels_for_plot = []
# table_data = []

# print("\nСравнение скорости сходимости метода Якоби")

# for name, A in matrices.items():
#     print(f"\n{name}")
    
#     is_dominated = True
#     for i in range(len(A)):
#         diag = abs(A[i, i])
#         off = np.sum(np.abs(A[i])) - diag
#         if diag <= off: is_dominated = False
#         print(f"  строка {i+1}: |{A[i,i]:+.1f}| = {diag:.1f}, сумма остальных = {off:.1f}, {'OK' if diag > off else 'ПЛОХО'}")
    
#     D_inv = np.linalg.inv(np.diag(np.diag(A)))
#     Bj = np.eye(len(A)) - D_inv @ A
#     rho = max(abs(np.linalg.eigvals(Bj)))
    
#     x, journal, status = jacobi(A, b, eps=1e-10, max_iter=1000)
#     iters = journal[-1]["iter"] if journal else 0
    
#     if 0 < rho < 1:
#         k_theor = int(np.ceil(np.log(1e-10) / np.log(rho)))
#     else:
#         k_theor = float('inf')
        
#     print(f"\nСпектральный радиус rho(Bj) = {rho:.4f}")
#     print(f"Статус: {status}")
#     print(f"Итераций (фактически): {iters}")
#     print(f"Теоретическая оценка: ~{k_theor}")
    
#     dom_str = "Да" if is_dominated else "Нет"
#     table_data.append((name, dom_str, iters, rho, k_theor, status))
#     journals_for_plot.append(journal)
#     labels_for_plot.append(name)


# print("\nИтоговая таблица")
# print(f"| {'Матрица':<18} | {'Доминир.':<10} | {'Итераций':<10} | {'rho(Bj)':<10} | {'Теор. оценка':<12} | {'Статус':<10} |")
# print("-" * 85)
# for row in table_data:
#     name, dom, iters, rho, k_theor, status = row
#     k_theor_str = f"~{k_theor}" if k_theor != float('inf') else "inf"
#     print(f"| {name:<18} | {dom:<10} | {iters:<10} | {rho:<10.4f} | {k_theor_str:<12} | {status:<10} |")


# print("\nВывод:")
# print("Скорость сходимости метода Якоби напрямую зависит от спектрального")
# print("радиуса матрицы перехода rho(Bj). Чем сильнее диагональное преобладание,")
# print("тем меньше rho(Bj) и тем быстрее метод сходится (A1).")
# print("При ослаблении преобладания rho(Bj) приближается к 1, и число итераций")
# print("резко возрастает (A2). Если преобладания нет, метод может сходиться")
# print("очень медленно или вовсе разойтись (A3).")

# plot_three_systems(journals_for_plot, labels_for_plot)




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