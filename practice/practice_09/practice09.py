import numpy as np

def print_augmented(A, b, title=""):
    """Печатает расширенную матрицу [A | b]."""
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")

def gauss_solve(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса с частичным выбором ведущего элемента.
    Возвращает вектор решения x.
    """
    A = [row[:] for row in A] # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")
    
    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        # 1. Выбор ведущего элемента: ищем максимум по модулю в столбце k
        pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")
        
        # 2. При необходимости меняем строки
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)
        
        # 3. Исключаем элементы под диагональю в столбце k
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)
    
    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
    return x


def gauss_solve_no_pivot(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса без выбора ведущего элемента.
    Возвращает вектор решения x.
    """
    A = [row[:] for row in A] # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")
    
    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        # 1. Проверка ведущего элемента 
        if abs(A[k][k]) < eps:
            raise ValueError(f"Нулевой или близкий к нулю ведущий элемент A[{k}][{k}]\nМетод без выбора ведущего элемента не может продолжаться")
        
        # 2. Исключаем элементы под диагональю в столбце k
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)
    
    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
            
    return x



# ── Задача 1. Система 4×4 с выбором ведущего элемента ──────
# A = [
#     [1, 2, 3, 4],
#     [2, 3, 4, 1],
#     [3, 4, 1, 2],
#     [4, 1, 2, 3],
# ]
# b = [30, 25, 24, 27]

# Ab = [
#     [1, 2, 3, 4],[30],
#     [2, 3, 4, 1],[25],
#     [3, 4, 1, 2],[24],
#     [4, 1, 2, 3],[27],
# ]
# print(f"Расширенная матрица [A|b]: {Ab}")

# n = 4 # размерность матрицы
# detA = np.linalg.det(A)
# rankA = np.linalg.matrix_rank(A)
# condA = np.linalg.cond(A)

# if detA != 0: 
#     print(f"По детерминанту система невырождена, detA = {detA}")
# elif detA == 0:
#     print(f"По детерминанту система вырождена, detA = {detA}")

# if rankA == n: 
#     print(f"По рангу система невырождена, rankA = {rankA}")
# elif rankA < n:
#     print(f"По рангу система вырождена, rankA = {rankA}")

# if condA < 10**10: 
#     print(f"Система обусловлена терпимо и не является почти вырожденной, condA = {condA}")
# elif rankA > 10**10:
#     print(f"Система обусловлена плохо и является почти вырожденной, condA = {condA}")

# print("\nРешение без выбора текущего элемента")
# x_nopivot = gauss_solve_no_pivot(A, b)
# print("\nРешение:", [round(v, 6) for v in x_nopivot])

# print("\nРешение с выбором текущего элемента")
# x = gauss_solve(A, b)
# print("\nРешение:", [round(v, 6) for v in x])
# print("Строки менялись местами 2 раза")

# # ── Проверка через NumPy ───────────────────────────────────
# x_np = np.linalg.solve(np.array(A, dtype=float), np.array(b, dtype=float))
# print(f"NumPy {x_np}\n")

# print("Метод        | Совпадает с NumPy | Решение")
# print("-"*50)
# print(f"Без выбора   | {np.allclose(x_np, x_nopivot)}              |  {x_nopivot}")
# print("-"*50)
# print(f"С выбором    | {np.allclose(x_np, x)}              |  {x}")

# print("\nПроверка ур-ний")

# # x1 + 2x2 + 3x3 + 4x4 = 30
# eq1 = 1*x[0] + 2*x[1] + 3*x[2] + 4*x[3]
# if eq1 == b[0]:
#     print(f"1) {eq1} == {b[0]}, верно")
# else:
#     print(f"1) {eq1} != {b[0]}, ошибка")

# # 2x1 + 3x2 + 4x3 + x4 = 25
# eq2 = 2*x[0] + 3*x[1] + 4*x[2] + 1*x[3]
# if eq2 == b[1]:
#     print(f"2) {eq2} == {b[1]}, верно")
# else:
#     print(f"2) {eq2} != {b[1]}, ошибка")

# # 3x1 + 4x2 + x3 + 2x4 = 24
# eq3 = 3*x[0] + 4*x[1] + 1*x[2] + 2*x[3]
# if eq3 == b[2]:
#     print(f"3) {eq3} == {b[2]}, верно")
# else:
#     print(f"3) {eq3} != {b[2]}, ошибка")

# # Уравнение 4: 4x1 + x2 + 2x3 + 3x4 = 27
# eq4 = 4*x[0] + 1*x[1] + 2*x[2] + 3*x[3]
# if eq4 == b[3]:
#     print(f"4) {eq4} == {b[3]}, верно")
# else:
#     print(f"4) {eq4} != {b[3]}, ошибка")

# print("\nВывод")
# print("В ходе решения потребовалось 2 перестановки строк.")
# print("В данной задаче pivoting не изменил ответ,")
# print("так как матрица хорошо обусловлена.")
# print("Если бы на главной диагонали оказался 0,")
# print("метод без выбора просто упал бы с ошибкой деления на ноль.")
# print("Pivoting гарантирует, что мы всегда делим на максимальный")
# print("по модулю элемент, сводя погрешность округления к минимуму.")
# print("В итоге Pivoting делает алгоритм численно устойчивым и универсальным.")




# # ── Задача 2. Вырожденная и почти вырожденная матрица ──────
# def analyze_system(name, A, b):
#     print(f"\nСлучай {name}")
    
#     A_np = np.array(A, dtype=float)
#     b_np = np.array(b, dtype=float)
    
#     detA = np.linalg.det(A_np)
#     rankA = np.linalg.matrix_rank(A_np)
    
#     Ab_np = np.column_stack((A_np, b_np))
#     rankAb = np.linalg.matrix_rank(Ab_np)
    
#     try:
#         condA = np.linalg.cond(A_np)
#         if np.isinf(condA):
#             cond_str = "бесконечность (матрица вырождена)"
#         else:
#             cond_str = f"{condA:.4f}"
#     except Exception:
#         cond_str = "бесконечность (матрица вырождена)"
        
#     n = len(A)
#     print(f"\tdet(A) = {detA:.4e}")
#     print(f"\trank(A) = {rankA}")
#     print(f"\trank([A|b]) = {rankAb}")
#     print(f"\tcond(A) = {cond_str}")
    
#     print(f"\nТип решения:")
#     if rankA != rankAb:
#         print("\tСистема несовместна (решений нет), rank(A) != rank([A|b])")
#     elif rankA == rankAb == n:
#         print("\tСистема имеет еддинственное решение, rank(A) = rank([A|b]) = n")
#     elif rankA == rankAb < n:
#         print("\tСистема имеет бесконечно много решений, rank(A) = rank([A|b]) < n")
        
#     print(f"\nЗапуск метода Гаусса (без выбора ведущего):")
#     try:
#         x = gauss_solve_no_pivot(A, b, verbose=False, eps=1e-12)
#         print(f"\tМетод завершился успешно. Решение: {x}")
#     except ValueError as e:
#         print(f"\tИсключение: {e} (В процессе прямого хода встретился ноль на диагонали)")
#     except ZeroDivisionError:
#          print("\tИсключение: Деление на ноль") 
#     return detA, rankA, rankAb, cond_str



# A_A = [[1, 2], [2, 4]]
# b_A = [3, 6]
# analyze_system("A (вырожденная, совместная)", A_A, b_A)

# A_B = [[1, 2], [2, 4]]
# b_B = [3, 7]
# analyze_system("B (вырожденная, несовместная)", A_B, b_B)

# A_C = [[1, 1], [1, 1.000001]]
# b_C = [2, 2.000001]
# analyze_system("C (почти вырожденная)", A_C, b_C)


# print("\nСлучай С. Ручное решение и сравнение")
   
# # Ручное решение
# # x1 + x2 = 2
# # x1 + 1.000001*x2 = 2.000001
# # Вычитаем первое из второго: 0.000001*x2 = 0.000001 => x2 = 1
# # Тогда x1 = 2 - 1 = 1
# print("Ручное решение: x1 = 1, x2 = 1")
# x_manual = [1.0, 1.0]
    
# # Решение через gauss_solve
# try:
#     x_gauss = gauss_solve_no_pivot(A_C, b_C, verbose=False, eps=1e-12)
#     print(f"gauss_solve (eps=1e-12): x1 = {x_gauss[0]:.6f}, x2 = {x_gauss[1]:.6f}")
#     error = np.linalg.norm(np.array(x_gauss) - np.array(x_manual))
#     print(f"Ошибка (норма разности): {error:.2e}")
# except Exception as e:
#     print(f"Ошибка при запуске gauss_solve: {e}")

# print("\nCлучай С. Изменение правой части b = [2, 2.000002]")
# b_C_new = [2, 2.000002]
    
# # Ручное решение для новой b
# # x1 + x2 = 2
# # x1 + 1.000001*x2 = 2.000002
# # Вычитаем: 0.000001*x2 = 0.000002 => x2 = 2
# # Тогда x1 = 2 - 2 = 0
# print("Ручное решение для новой b: x1 = 0, x2 = 2")
    
# try:
#     x_gauss_new = gauss_solve_no_pivot(A_C, b_C_new, verbose=False, eps=1e-12)
#     print(f"gauss_solve для новой b: x1 = {x_gauss_new[0]:.6f}, x2 = {x_gauss_new[1]:.6f}")
#     delta_x = np.linalg.norm(np.array(x_gauss_new) - np.array(x_gauss))
#     print(f"Изменение решения (по норме): {delta_x:.4f}")
#     print("Объяснение: Малое изменение правой части (на 1e-6) привело к")
#     print("значительному изменению решения (на ~1.0). Это классический")
#     print("пример плохой обусловленности (cond(A) очень велика).")
# except Exception as e:
#      print(f"Ошибка: {e}")

# # Заголовки таблицы (ширина колонок подобрана под содержимое)
# header = f"\n| {'Случай':<6} | {'det(A)':<12} | {'rank(A)':<7} | {'rank([A|b])':<11} | {'cond(A)':<12} | {'Тип решения':<28} | {'Результат gauss_solve':<20} |"
# print(header)
# print("-" * 115)
    
# # Данные для строк
# rows = [
#     ("A", "0.0", "1", "1", "беск.", "Бесконечно много", "ValueError (вырождена)"),
#     ("B", "0.0", "1", "2", "беск.", "Нет решений", "ValueError (вырождена)"),
#     ("C", "1e-06", "2", "2", "~ 4e+06", "Единственное", "Найдено, но неустойчиво")
# ]
    
# # Печатаем строки с выравниванием
# for row in rows:
#     print(f"| {row[0]:<6} | {row[1]:<12} | {row[2]:<7} | {row[3]:<11} | {row[4]:<12} | {row[5]:<28} | {row[6]:<20} |")
        
# print("=" * 115)

# print("\nОбъяснение")
# print("det(A) = 0 (Случаи А и В). Это строго вырожденная матрица.")
# print("Система либо не имеет решений, либо имеет их бесконечно много.")
# print("Метод Гаусса ломается (деление на ноль).")
# print("det(A) примерно равному 0 (Случай С). Это почти вырожденная матрица.")
# print("Формально решение единственное, но оно крайне неустойчиво")
# print("к малым ошибкам (в правой части или при округлении).")
# print("cond(A) показывает, во сколько раз может возрасти ошибка.")

# print("\nВывод")
# print("det(A) = 0, то Метод Гаусса упадет с ошибкой (деление на ноль).")
# print("rank(A) < n, то система вырождена (нет решений или бесконечно много).")
# print("det(A) примерно равен 0 (cond(A) огромен), то метод формально сработает, но")
# print("результат будет крайне неустойчив к малейшим погрешностям.")
# print("В итоге det и rank показывают, можно ли вообще решать систему,")
# print("а cond показывает, можно ли доверять полученному ответу.")

