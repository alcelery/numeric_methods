# Практическая работа: Задачи на отработку (2 задачи)

**Студент:** Кошина Александра Олеговна
**Дата:** 02.12.2026

---

### Задача 1. Система с перестановкой строк и проверкой pivoting

**Условие:** Дана система уравнений:

$$
\begin{cases}
2x_1 + 4x_2 - 2x_3 = 2 \\
x_1 + 3x_2 + x_3 = 7 \\
3x_1 + 5x_2 - 3x_3 = 1
\end{cases}
$$

1. Запишите расширенную матрицу $[A|B]$.
2. Вычислите $\det A$. Убедитесь, что матрица невырождена.
3. Реализуйте метод Гаусса **без выбора ведущего элемента**. Выведите этапы преобразования и решение.
4. Реализуйте метод Гаусса **с частичным выбором ведущего элемента**. Выведите этапы. Обратите внимание: на первом шаге ведущий элемент в первом столбце — это $a_{31} = 3$, поэтому строки придется переставить. Сколько перестановок произошло?
5. Сравните решения обоих вариантов и с `numpy.linalg.solve`. Совпадают ли они?
6. Подставьте решение в каждое уравнение — проверьте сходимость.

**Что сдать:**
* скрипт с обоими вариантами;
* журналы итераций;
* таблица:

| Вариант | Решение | Совпадает с NumPy | Перестановок строк |
| :--- | :--- | :--- | :--- |
| Без pivoting | ... | ... | ... |
| С pivoting | ... | ... | ... |

* вывод (2–3 предложения): почему в этой системе pivoting срабатывает уже на первом шаге; что было бы, если бы мы делили на $a_{11} = 2$ вместо $a_{31} = 3$.

### Скрипт:

``` python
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

# ── Задача 1. Система с перестановкой строк и проверкой pivoting ──────
A = [
    [2, 4, -2],
    [1, 3, 1],
    [3, 5, -3]
]
b = [2, 7, 1]

print("Задача 1")

print_augmented(A, b, "\nРасширенная матрица [A | b]")

detA = np.linalg.det(np.array(A))
print(f"\ndet(A) = {detA}")
if detA != 0:
    print("\tМатрица невырождена")
elif detA == 0:
    print("\tМатрица вырождена")

print("\nМетод гаусса без выбора текущего элемента")
x_no_pivot = gauss_solve_no_pivot(A, b, verbose=True)
print(f"\nРешение (без pivoting): {np.round(x_no_pivot, 4)}")

print("\nМетод Гаусса с выбором")
x_pivot = gauss_solve(A, b, verbose=True)
print(f"\nРешение (с pivoting): {np.round(x_pivot, 4)}")

print("\nСравнение решений")
x_np = np.linalg.solve(np.array(A), np.array(b))
print(f"Решение NumPy: {np.round(x_np, 4)}")
match_no_pivot = np.allclose(x_no_pivot, x_np)
match_pivot = np.allclose(x_pivot, x_np)
print(f"Совпадает без pivoting: {match_no_pivot}")
print(f"Совпадает с pivoting:   {match_pivot}")

print("\nПроверка сходимости")

eq1 = 2*x_pivot[0] + 4*x_pivot[1] - 2*x_pivot[2]
eq2 = 1*x_pivot[0] + 3*x_pivot[1] + 1*x_pivot[2]
eq3 = 3*x_pivot[0] + 5*x_pivot[1] - 3*x_pivot[2]

if eq1 == b[0]:
    print("Уравнение 1: сходиться")
else:
    print("Уравнение 1: не сходиться")

if eq2 == b[1]:
    print("Уравнение 2: сходиться")
else:
    print("Уравнение 2: не сходиться")

if eq3 == b[2]:
    print("Уравнение 3: сходиться")
else:
    print("Уравнение 3: не сходиться")


print("\nИтоговая таблица")
print(f"| {'Вариант':<12} | {'Решение':<25} | {'Совпадает с NumPy':<18} | {'Перестановок строк':<20} |")
print("-" * 85)
print(f"| {'Без pivoting':<12} | {str(np.round(x_no_pivot, 2)):<25} | {str(match_no_pivot):<18} | {'0 (нет перестановок)':<20} |")
print(f"| {'С pivoting':<12} | {str(np.round(x_pivot, 2)):<25} | {str(match_pivot):<18} | {'1':<20} |")

print("\nВывод:")
print("В данной системе pivoting срабатывает уже на первом шаге, так как")
print("максимальный элемент в первом столбце (a31 = 3) больше диагонального (a11 = 2).")
print("Перестановка строк необходима, чтобы избежать деления на 2 и использовать")
print("наибольший элемент (3) в качестве ведущего. Это уменьшает вычислительную")
print("погрешность, хотя в данном случае оба метода дали точный ответ.")
```

### Журналы:

![Журнал](./img/task1_tab1.png)

![Журнал](./img/task1_tab2.png)

### Таблица:

![Таблица](./img/task1_tab3.png)

### Вывод:

![Вывод](./img/task1_conclusion.png)

---

### Задача 2. Диагональное преобладание и его потеря

**Условие.** Рассмотрите две системы с одинаковой матрицей, но разными правыми частями.

**Система A (с диагональным преобладанием):**

$$
A = \begin{pmatrix}
10 & 2 & 1 \\
1 & 8 & 2 \\
2 & 1 & 12
\end{pmatrix}, \quad
b = \begin{pmatrix}
10 \\
11 \\
16
\end{pmatrix}
$$

**Система B (диагональное преобладание нарушено):**

$$
A = \begin{pmatrix}
1 & 2 & 10 \\
2 & 8 & 1 \\
12 & 1 & 2
\end{pmatrix}, \quad
b = \begin{pmatrix}
10 \\
11 \\
16
\end{pmatrix}
$$

1. Для каждой матрицы проверьте **диагональное преобладание** по строкам:  
   $|a_{ii}| > \sum_{j \neq i} |a_{ij}|$. Заполните таблицу.
2. Вычислите $\det A$ и $\text{cond}(A)$ для обеих матриц.
3. Решите систему A методом Гаусса **без pivoting** и **с pivoting**. Сравните с `numpy.linalg.solve`. Насколько велика ошибка в каждом случае?
4. Решите систему B методом Гаусса **без pivoting**. Что произойдет на первом шаге? Выведите этапы — обратите внимание на ведущий элемент $a_{11} = 1$ при наличии $a_{31} = 12$.
5. Решите систему B **с pivoting**. Сравните с NumPy. Насколько pivoting улучшил точность?
6. Объясните (3–4 предложения): почему диагональное преобладание — достаточное условие устойчивости метода Гаусса без pivoting; почему его потеря в системе B приводит к проблемам, даже если $\det A \neq 0$.

**Что сдать:**

* скрипт;
* таблица:

| Система | Диагональное преобладание | $\det A$ | $\text{cond}(A)$ | Ошибка без pivoting | Ошибка с pivoting |
| :--- | :--- | :--- | :--- | :--- | :--- |
| A | ... | ... | ... | ... | ... |
| B | ... | ... | ... | ... | ... |

* вывод (3–4 предложения): как диагональное преобладание связано с устойчивостью метода Гаусса; почему pivoting спасает систему B, но не делает ее «хорошо обусловленной».

### Скрипт:

``` python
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

# ── Задача 2. Диагональное преобладание и его потеря ──────
A_A = np.array([
    [10, 2, 1],
    [1, 8, 2],
    [2, 1, 12]
])
b = np.array([13, 11, 15])
A_B = np.array([
    [1, 2, 10],
    [12, 8, 1],
    [2, 1, 2]
])


print("Задача 2")

def analyze_system(name, A, b):
    print(f"\n--- Система {name} ---")
    print("Матрица A:")
    print(A)
    
    is_dominated = True
    print("Проверка диагонального преобладания:")
    for i in range(len(A)):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        if diag > off:
            status = 'ок'
        else:
            status = 'плохо'
        if diag <= off: is_dominated = False
        print(f"строка {i+1}: |{A[i,i]}| = {diag}, сумма остальных = {off} , следовательно его статус {status}")
    
    detA = np.linalg.det(A)
    condA = np.linalg.cond(A)
    print(f"\ndet(A) = {detA}")
    print(f"cond(A) = {condA}")
    
    x_exact = np.linalg.solve(A, b)
    
    print(f"\nМетод Гаусса без pivoting:")
    try:
        x_no_pivot = gauss_solve_no_pivot(A.tolist(), b.tolist(), verbose=False)
        error_no_pivot = np.linalg.norm(np.array(x_no_pivot) - x_exact)
        print(f"Решение: {np.round(x_no_pivot, 4)}")
        print(f"Ошибка (норма разности с точным): {error_no_pivot}")
        status_no_pivot = "Успешно"
    except Exception as e:
        print(f"Ошибка: {e}")
        error_no_pivot = float('nan')
        status_no_pivot = "Ошибка/Вырождена"
        
    print(f"\nМетод Гаусса с pivoting:")
    try:
        x_pivot = gauss_solve(A.tolist(), b.tolist(), verbose=False)
        error_pivot = np.linalg.norm(np.array(x_pivot) - x_exact)
        print(f"Решение: {np.round(x_pivot, 4)}")
        print(f"Ошибка (норма разности с точным): {error_pivot:.4e}")
        status_pivot = "Успешно"
    except Exception as e:
        print(f"Ошибка: {e}")
        error_pivot = float('nan')
        status_pivot = "Ошибка/Вырождена"

    x_np = np.linalg.solve(A, b)
    match_no_pivot = np.allclose(x_no_pivot, x_np) if status_no_pivot == "Успешно" else False
    match_pivot = np.allclose(x_pivot, x_np) if status_pivot == "Успешно" else False

    return is_dominated, detA, condA, error_no_pivot, error_pivot, status_no_pivot, status_pivot

dom_A, det_A, cond_A, err_np_A, err_p_A, st_np_A, st_p_A = analyze_system("A", A_A, b)
dom_B, det_B, cond_B, err_np_B, err_p_B, st_np_B, st_p_B = analyze_system("B", A_B, b)

print("\nВывод для системы В")
print("В первом шагу ведущий элемент a11 = 1,")
print("но максимальный в столбце — это a21 = 12.")
print("Поэтому программа должна поменять строки 1 и 2 местами.")


print("\nИтоговая таблица")
print(f"| {'Система':<7} | {'Диаг. преобл.':<14} | {'det A':<10} | {'cond(A)':<10} | {'Ошибка без piv':<15} | {'Ошибка с piv':<15} |")
print("-" * 80)
print(f"| {'A':<7} | {'Да' if dom_A else 'Нет':<14} | {det_A:<10.2f} | {cond_A:<10.2f} | {err_np_A:<15.4e} | {err_p_A:<15.4e} |")
print(f"| {'B':<7} | {'Да' if dom_B else 'Нет':<14} | {det_B:<10.2f} | {cond_B:<10.2f} | {err_np_B:<15.4e} | {err_p_B:<15.4e} |")

print("\nВывод:")
print("Диагональное преобладание — это достаточное условие устойчивости метода Гаусса.")
print("В системе A оно есть, поэтому метод работает стабильно даже без pivoting.")
print("Но в системе B диагональное преобладание нарушено, потому что матрица плохо обусловлена.")
print("Без pivoting метод Гаусса может дать огромную ошибку из-за деления на малый")
print("ведущий элемент (a11 = 1) и накопления погрешностей округления.")
print("Pivoting спасает систему B от катастрофической потери точности,")
print("так как заставляет алгоритм делить на максимальный элемент (12).")
print("Однако pivoting не делает матрицу хорошо обусловленной. Система B все равно")
print("остается чувствительной к малым изменениям входных данных, т.к. высокий cond(A),")
print("pivoting лишь минимизирует вычислительную ошибку самого алгоритма.")
```

### Таблица:

![Таблица](./img/task2_tab1.png)

### Вывод:

![Вывод](./img/task2_conclusion.png)

---