# Домашнее задание

**Студент:** Кошина Александра Олеговна

**Дата:** 01.12.2026

---

## Задача 1. Базовая бисекция с журналом

**Условие.** Дана функция f(x) = x3 − 2x − 5.
1. Проверьте смену знака на отрезке [2, 3]: вычислите f(2) и f(3).
2. Реализуйте (или используйте готовую из лекции) функцию bisection(f, a, b, eps,
max_iter) , которая возвращает корень и журнал итераций.
3. Найдите корень с точностью ε = 10−6. Выведите журнал в виде таблицы: k | a | b | c | f(c) | b-a .
4. Проверьте результат: подставьте найденный корень в f(x) — должно получиться |f(x)| < 10−6.
**Ответьте (1–2 предложения):**
- На какой итерации длина интервала впервые стала меньше 10−6?
- Совпадает ли это число с теоретической оценкой log₂(Δ₀ / ε)?

### Скрипт

```python
    print("Задание 1")
    
    f = lambda x: x**3 - 2*x - 5
    print(f"Проверка знаков: f(2) = {f(2)}, f(3) = {f(3)}")
    print("Знаки разные, корень на отрезке [2, 3] существует.\n")

    eps = 1e-6
    root, journal, status = bisection(f, 2, 3, eps=eps)
    print_journal(journal, f"Бисекция: f(x) = x^3 - 2x - 5, [2, 3], eps={eps}")

    print(f"\nНайденный корень: {root}")
    print(f"Значение f(root): {f(root)}")
    print(f"Проверка |f(x)| < {eps}: {abs(f(root)) < eps}")

    print("\nОтветы на вопросы:")

    first_iter_below_eps = None
    for row in journal:
        if row['length'] < eps:
            first_iter_below_eps = row['iter']
            break

    if first_iter_below_eps:
        print(f"\t1. Длина интервала впервые стала меньше {eps} на итерации {first_iter_below_eps}")
    else:
        print(f"\t1. Длина интервала не достигла {eps}")

    delta= 3 - 2
    theo_iters = math.ceil(math.log2(delta / eps))
    print(f"\t2.Теоретическая оценка log2(Δ0 / ε) = {theo_iters} итераций.")
    if first_iter_below_eps == theo_iters:
        print(f"\t Это совпадает с фактическим числом ({first_iter_below_eps})") 
    else:
        print(f"\t Это не совпадает с фактическим числом ({first_iter_below_eps})")
```

### Вывод программы

![output](./screens/task1_output.png)

### Ответы на вопросы

![answers](./screens/task1_answ.png)

---

## Задача 2. Все корни на отрезке

**Условие.** Дана функция f(x) = x3 − 4x.
1. Постройте график f(x) на отрезке [−3, 3] (можно через matplotlib , можно просто таблицей значений с шагом 0.5).
2. Локализуйте все корни: найдите три интервала, на каждом из которых f меняет знак. Подсказка: корни — целые числа проверьте значения −3, −2, −1, 0, 1, 2, 3.
3. Примените бисекцию к каждому интервалу с ε = 10−8.
4. Сравните результаты с аналитическим решением: x3 − 4x = x(x−2)(x+2) = 0 → корни −2, 0, 2.
5. Выведите таблицу: интервал | корень (числ.) | корень (аналит.) | |Δ| | итераций.

**Ответьте (1–2 предложения):**
- Одинаковое ли число итераций для всех трёх корней? Почему?
- Что произойдёт, если применить бисекцию к интервалу [−3, 3] целиком (без локализации)? Запустите и посмотрите, какой корень найдётся.

### Скрипт

```python
    print("\nЗадание 2")

    f = lambda x: x**3 - 4*x
    x_plot = np.linspace(-3, 3, 400)
    y_plot = f(x_plot)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x_plot, y_plot, label="f(x) = x³ - 4x", color="blue", linewidth=2)
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("f(x)", fontsize=12)
    ax.set_title("График f(x) = x³ - 4x на [-3, 3]", fontsize=14, fontweight="bold")
    ax.grid(True, alpha=0.3)
    ax.legend()
    plt.show()

    # Корни: -2, 0, 2.
    intervals = [(-2.5, -1.5), (-0.5, 0.5), (1.5, 2.5)]
    print("\nВыбранные интервалы для локализации:", intervals)

    print("\n" + "-"*70)
    print(f"{'Интервал':>15} | {'Корень (числ.)':>15} | {'Корень (аналит.)':>16} | {'|Δ| (абс.ош.)':>15} | {'Итераций':>8}")
    print("-" * 70)

    eps = 1e-8
    exact_roots = [-2.0, 0.0, 2.0]
    for i, (a, b) in enumerate(intervals):
        root, journal, status = bisection(f, a, b, eps=eps)
        iters = len(journal)
        exact = exact_roots[i]
        abs_err = abs(root - exact)
        int_str = f"[{a}, {b}]"
        print(f"{int_str:>15} | {root:>15.8f} | {exact:>16.1f} | {abs_err:>15.2e} | {iters:>8}")

    print("\nОтветы на вопросы:")
    print("\t1.Число итераций для всех трех корней одинаково")
    print("\t Потому что метод бисекции делит интервал пополам, а длина всех интервалов")
    print("\t будет равна 1. Точность eps=1e-8 фиксирована и Формула n >= log2(Δ0/eps)")
    print("\t дает одинаковый результат log2(1/1e-8) примерно равно 27 итераций")
    print("\t2.Запуск бисекции на интервале [-3, 3] целиком:")
    a_whole, b_whole = -3, 3
    root_whole, journal_whole, status_whole = bisection(f, a_whole, b_whole, eps=eps)
    print(f"\t Найденный корень: {root_whole}")
    print(f"\t Итераций: {len(journal_whole)}")
    print(f"\t Найден корень c = ({a_whole} + {b_whole})/2 = 0.")
    print("\t Так как f(0) = 0, метод сразу попал в точный корень")
    print("\t Если бы f(0) не было нулем, метод все равно нашел бы только один корень")
```

### Вывод программы

![output](./screens/task2_output.png)

### График

![graph](./screens/task2_graph.png)

### Ответы на вопросы

![answers](./screens/task2_answ.png)

---

## Задача 3. Влияние точности на число итераций

**Условие.** Возьмите функцию f(x) = ex − 3x (у неё два корня).
1. Локализуйте один корень на отрезке [0, 1]. Проверьте: f(0) = 1 > 0, f(1) ≈ −0.28 < 0 — смена знака есть.
2. Запустите бисекцию для ε = 10−2, 10−4, 10−6, 10−8, 10−10.
3. Постройте таблицу: ε | число итераций | длина финального интервала ||f(корень)|.
4. Постройте график: по оси X — ε (в лог-шкале), по оси Y — число итераций. Убедитесь, что зависимость линейная в полулогарифмических координатах.
5. Проверьте теоретическую формулу: n ≥ log₂(Δ₀ / ε), где Δ₀ = 1. Сравните с фактическим числом итераций.

**Ответьте (2-3 предложения):**
- Каждое увеличение точности на 2 порядка (например, 10−4 → 10−6) — на сколько итераций увеличивает работу? Совпадает ли это с теорией?
- Почему метод бисекции называют «гарантированно сходящимся, но медленным»?

### Скрипт

```python
    print("\nЗадание 3")
    f = lambda x: np.exp(x) - 3*x

    print(f"Проверка знаков: f(0) = {f(0):.4f} (>0), f(1) = {f(1):.4f} (<0)")
    print("Знаки разные, корень на отрезке [0, 1] существует.\n")

    eps_values = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
    delta_0 = 1.0 

    print("-" * 75)
    print(f"{'eps':>8} | {'Итераций':>10} | {'Длина финального интервала':>28} | {'|f(корень)|':>15}")
    print("-" * 75)
    results = []
    for eps in eps_values:
        root, journal, status = bisection(f, 0, 1, eps=eps)
        iters = len(journal)
        final_length = journal[-1]['length'] if journal else (1.0 - 0.0)
        f_val = abs(f(root))
        results.append({'eps': eps, 'iters': iters})
        print(f"{eps:>8.0e} | {iters:>10} | {final_length:>28.2e} | {f_val:>15.2e}")

    eps_array = np.array([r['eps'] for r in results])
    iters_array = np.array([r['iters'] for r in results])
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.semilogx(eps_array, iters_array, marker='o', linestyle='-', color='blue', linewidth=2, markersize=8)
    theo_iters = [math.ceil(math.log2(delta_0 / eps)) for eps in eps_array]
    ax.semilogx(eps_array, theo_iters, marker='o', color='red', linewidth=2, label='log2(Δ0/ε)')
    ax.set_xlabel("Точность ε", fontsize=12)
    ax.set_ylabel("Число итераций", fontsize=12)
    ax.set_title("Зависимость числа итераций от точности", fontsize=14, fontweight="bold")
    ax.grid(True, alpha=0.3, which="both")
    ax.legend()
    plt.show()

    print("\nСравнение с теоретической оценкой")
    print(f"{'eps':>8} | {'Факт. итераций':>15} | {'Теория (log2(Δ0/ε))':>22}")
    print("-" * 55)
    for eps in eps_values:
        fact_iters = next(r['iters'] for r in results if r['eps'] == eps)
        theo_iters = math.ceil(math.log2(delta_0 / eps))
        print(f"{eps:>8.0e} | {fact_iters:>15} | {theo_iters:>22}")

    print("\nОтветы на вопросы:")
    print("\t1.Каждое увеличение точности увеличивает число итераций примерно на 7")
    print("\t По теории при уменьшении eps в 100 раз, n растет на log2(100), то есть 6.64 шага")
    print("\t И это совпадает с теорией и данными таблицы")
    print("\t2.Метод биссекции называют гарантированно сходящийся, потому что")
    print("\t если функция непрерывна и меняет знак на [a, b], метод всегда найдет корень")
    print("\t И его называбт медленным, потому что на каждой итерации интервал уменьшается всего")
    print("\t в 2 раза. Ид ля достижения точности 10^-10 требуется примерно 34 итерации,")
    print("\t тогда как метод Ньютона делает это за 5-6 шагов.")
```

### Вывод программы

![output](./screens/task3_output.png)

### График

![graph](./screens/task3_graph.png)

### Ответы на вопросы

![answers](./screens/task3_answ.png)