# Домашнее задание

**Студент:** Кошина Александра Олеговна

**Дата:** 01.12.2026

---

## Задача 1. Найти корень полинома тремя методами

**Условие.** Дана функция f(x) = x³ − 2x − 5.
1. Локализуйте корень: постройте график на [−1, 3] или проверьте смену знака f(2) и f(3).
2. Найдите корень тремя методами с точностью ε = 10−10: 
    - бисекция на найденном интервале;
    - Ньютон (f′(x) = 3x² − 2), старт — левая граница интервала;
    - секущие, две точки — левая и правая границы интервала.
3. Выведите журнал для Ньютона и для секущих.
4. Постройте таблицу:

![table task](./screens/t1_table.png)

**Вывод:** во сколько раз Ньютон быстрее бисекции? Совпадают ли корни до 10^−10?

### Скрипт

```python
    print("Задание 1")
    f = lambda x: x**3 - 2*x - 5
    df = lambda x: 3*x**2 - 2

    print("\nЛокализация корня:")
    print(f"f(2) = {f(2)} (< 0)")
    print(f"f(3) = {f(3)} (> 0)")
    print("Знаки разные, корень находится на отрезке [2, 3]\n")

    x_plot = np.linspace(-1, 3, 400)
    y_plot = f(x_plot)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x_plot, y_plot, label="f(x) = x³ - 2x - 5", color="blue", linewidth=2)
    ax.set_title("График f(x) = x³ - 2x - 5", fontsize=14)
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("f(x)", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend()
    plt.show()

    eps = 1e-10
    a, b = 2, 3

    # Бисекция
    root_b, journal_b, status_b = bisection(f, a, b, eps=eps)
    iter_b = len(journal_b)
    print(f"Бисекция: корень = {root_b}, итераций = {iter_b}")

    # Ньютон
    root_n, journal_n, status_n = newton(f, df, x0=a, eps=eps)
    iter_n = len(journal_n)
    print(f"Ньютон: корень = {root_n}, итераций = {iter_n}")

    # Секущие
    root_s, journal_s, status_s = secant(f, x0=a, x1=b, eps=eps)
    iter_s = len(journal_s)
    print(f"Секущие: корень = {root_s}, итераций = {iter_s}")

    print("\nЖурналы итераций")

    print_journal_newton(journal_n, "Метод Ньютона (x0=2)")
    print_journal_secant(journal_s, "Метод секущих (x0=2, x1=3)")

    print("\nИтоговая таблица")
    print(f"{'Метод':>15} | {'Корень':>18} | {'Итераций':>10}")
    print("-" * 50)
    print(f"{'Бисекция':>15} | {root_b:>18.12f} | {iter_b:>10}")
    print(f"{'Секущие':>15} | {root_s:>18.12f} | {iter_s:>10}")
    print(f"{'Ньютон':>15} | {root_n:>18.12f} | {iter_n:>10}")

    print("\nВывод")
    print(f"\t1.Совпадают ли корни до 10^-10?")
    if abs(root_b - root_n) < eps and abs(root_b - root_s) < eps:
        print("\tДа")
    else: 
        print("\tНет")
    
    print(f"\t2.Во сколько раз Ньютон быстрее бисекции?")
    print(f"\t Бисекция: {iter_b} итераций.")
    print(f"\t Ньютон:   {iter_n} итераций.")
    print(f"\t Ньютон быстрее в {iter_b / iter_n} раз.")
```

### Вывод программы

![output](./screens/task1_output.png)

### График

![graph](./screens/task1_graph.png)

### Вывод

![itog](./screens/task1_itog.png)

---

## Задача 2. Сравнить на функции с плохим стартом

**Условие.** Дана функция f(x) = x³ − 2x + 2. У неё один действительный корень (около −1769).
1. Постройте график на [−3, 3]. Убедитесь, что корень один.
2. Запустите Ньютона с x₀ = 0. Выведите журнал. Что происходит с f′(xk) и с шагом?
3. Запустите Ньютона с x₀ = −2. Сколько итераций?
4. Запустите секущие с x₀ = −2, x₁ = −1. Сколько итераций?
5. Запустите бисекцию на [−2, −1]. Сколько итераций?
6. Постройте таблицу:

![table task](./screens/t2_table.png)

**Вывод:** почему Ньютон с x₀ = 0 не сходится? Связано ли это с f′(xk)?

### Скрипт

```python
    print("Задание 2")
    f = lambda x: x**3 - 2*x + 2
    df = lambda x: 3*x**2 - 2

    print("\nСтроим график для локализации")
    x_plot = np.linspace(-3, 3, 400)
    y_plot = f(x_plot)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x_plot, y_plot, label="f(x) = x³ - 2x + 2", color="blue", linewidth=2)
    ax.set_title("График f(x) = x³ - 2x + 2 на [-3, 3]", fontsize=14, fontweight="bold")
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("f(x)", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend()
    plt.show()
    print("На графике видно, что функция пересекает ось X только один раз в районе -1.769.\n")

    eps = 1e-9

    print("Метод Ньютона с x0 = 0")
    root_n0, journal_n0, status_n0 = newton(f, df, x0=0, eps=eps, max_iter=20)
    print_journal_newton(journal_n0, "Ньютон: x0 = 0")
    print(f"Статус: {status_n0}, итераций: {len(journal_n0)}")
    print("х прыгает между 0 и 1. Цикла сходимости нет.\n")

    print("Метод Ньютона с x0 = -2")
    root_n2, journal_n2, status_n2 = newton(f, df, x0=-2, eps=eps)
    print_journal_newton(journal_n2, "Ньютон: x0 = -2")
    print(f"Корень: {root_n2}, итераций: {len(journal_n2)}\n")

    print("Метод секущих с x0=-2, x1=-1")
    root_s, journal_s, status_s = secant(f, x0=-2, x1=-1, eps=eps)
    print_journal_secant(journal_s, "Секущие: x0=-2, x1=-1")
    print(f"Корень: {root_s}, итераций: {len(journal_s)}\n")

    print("Метод бисекции на [-2, -1]")
    print(f"f(-2) = {f(-2)} (<0), f(-1) = {f(-1)} (>0) знаки разные, бисекция сработает")

    try:
        root_b, journal_b, status_b = bisection(f, -2, -1, eps=eps)
        print(f"Корень: {root_b:.9f}, итераций: {len(journal_b)}\n")
    except Exception as e:
        print(f"Ошибка бисекции: {e}")
        root_b, len_journal_b = None, "Ошибка"

    
    print("\nИтоговая таблица")
    print(f"{'Метод':>15} | {'Старт':>10} | {'Корень':>15} | {'Итераций':>10}")
    print("-" * 60)
    print(f"{'Ньютон':>15} | {'x0 = 0':>10} | {'Не сошелся':>15} | {len(journal_n0):>10}")
    print(f"{'Ньютон':>15} | {'x0 = -2':>10} | {root_n2:>15.9f} | {len(journal_n2):>10}")
    print(f"{'Секущие':>15} | {'-2, -1':>10} | {root_s:>15.9f} | {len(journal_s):>10}")
    print(f"{'Бисекция':>15} | {'[-2, -1]':>10} | {root_b:>15.9f} | {len(journal_b):>10}")

    print("\nВывод:")
    print("Почему Ньютон с x0=0 не сходится?")
    print("Ньютон с x0=0 не сходится, потому что касательная в точке x0=0: f'(0) = -2.")
    print("Точка пересечения с осью X: x1 = 1. Из x1=1 касательная возвращает нас обратно в x0=0.")
    print("Возникает зацикливание. Это связано с тем, что производная f'(x) мала")
    print("по модулю вблизи этих точек, а сама функция ведет себя нелинейно.")
```

### Вывод программы

![output](./screens/task2_output1.png)

![output](./screens/task2_output2.png)

### График

![graph](./screens/task2_graph.png)

### Вывод

![itog](./screens/task2_itog.png)

---

## Задача 3. Уравнение с параметром

**Условие.** Дано уравнение f(x) = cos x − kx = 0, где k > 0.
1. Для k = 0.5 локализуйте корень на [0, 2] и найдите его тремя методами (бисекция, Ньютон,секущие) с ε = 10−10. f′(x) = −sin x − k.
2. Для k = 1, 2, 5 повторите только методом Ньютона. Постройте таблицу:

![table task](./screens/t3_table1.png)

3. Для k = 0.5 прогоните метод Ньютона с ε = 10−4, 10−8, 10−12. Постройте таблицу:

![table task](./screens/t3_table2.png)

**Вывод:** как параметр k и точность ε влияют на число итераций? Совпадает ли рост числа итераций с теоретической оценкой (квадратичная сходимость — примерно +1 итерация на каждые два знака точности)?

### Скрипт

```python
    print("Задание 3")
    # f(x) = cos(x) - k*x
    # f'(x) = -sin(x) - k

    print("\nk = 0.5, три метода (eps=1e-10)")
    k1 = 0.5
    f1 = lambda x: np.cos(x) - k1 * x
    df1 = lambda x: -np.sin(x) - k1
    eps1 = 1e-10
    a, b = 0, 2
    print(f"Проверка знаков: f(0) = {f1(0)}, f(2) = {f1(2)}")

    # Бисекция
    root_b, journal_b, _ = bisection(f1, a, b, eps=eps1)
    # Ньютон
    root_n, journal_n, _ = newton(f1, df1, x0=a, eps=eps1)
    # Секущие
    root_s, journal_s, _ = secant(f1, x0=a, x1=b, eps=eps1)

    print(f"{'Метод':>12} | {'Корень':>16} | {'Итераций':>10}")
    print("-" * 45)
    print(f"{'Бисекция':>12} | {root_b:>16.10f} | {len(journal_b):>10}")
    print(f"{'Ньютон':>12} | {root_n:>16.10f} | {len(journal_n):>10}")
    print(f"{'Секущие':>12} | {root_s:>16.10f} | {len(journal_s):>10}")


    print("\nЗависимость от k (только Ньютон, eps=1e-10)")
    k_values = [0.5, 1, 2, 5]
    eps2 = 1e-10

    print(f"{'k':>5} | {'Корень':>16} | {'Итераций':>10}")
    print("-" * 35)

    for k in k_values:
        f_k = lambda x, k=k: np.cos(x) - k * x
        df_k = lambda x, k=k: -np.sin(x) - k
        root, journal, status = newton(f_k, df_k, x0=1, eps=eps2)
        print(f"{k:>5} | {root:>16.10f} | {len(journal):>10}")


    print("\nВлияние точности eps (k=0.5, Ньютон)")
    eps_values = [1e-4, 1e-8, 1e-12]
    k3 = 0.5
    f3 = lambda x: np.cos(x) - k3 * x
    df3 = lambda x: -np.sin(x) - k3

    x_exact, _, _ = bisection(f3, 0, 2, eps=1e-15)

    print(f"{'eps':>8} | {'Итераций':>10} | {'Фактическая ошибка':>20}")
    print("-" * 45)

    for eps in eps_values:
        root, journal, _ = newton(f3, df3, x0=1, eps=eps)
        actual_error = abs(root - x_exact)
        print(f"{eps:>8.0e} | {len(journal):>10} | {actual_error:>20.2e}")


    print("\nВывод:")
    print("При увеличении k корень смещается ближе к 0, но число итераций")
    print("метода Ньютона остается примерно одинаковым, так как")
    print("производная f'(x) = -sin(x) - k не обращается в ноль вблизи корня")
    print("При уменьшении eps в 10^4 раз число итераций увеличивается примерно на 2-3 (квадратичная сходимость)")
    print("При переходе от 1e-8 к 1e-12 - еще на 2-3 итерации")
    print("В теории +1 итерация на каждые 2 знака точности")
    print("И это полностью подтверждается, потому что рост числа итераций соответствует квадратичной сходимости")
```

### Вывод программы

![output](./screens/task3_output.png)

### Вывод

![itog](./screens/task3_itog.png)