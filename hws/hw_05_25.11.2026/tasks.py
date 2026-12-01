import math
import matplotlib.pyplot as plt
import numpy as np

def bisection(f, a, b, eps=1e-9, max_iter=200):
    """
        Метод половинного деления с журналом итераций.

        Возвращает: (корень, журнал, статус)
            статус = 'ok' — достигнута точность по длине интервала
            статус = 'f_zero' — f(c) == 0 (точное попадание)
            статус = 'max_iter' — исчерпан лимит итераций
    """

    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}")

    journal = [] # список словарей — каждая запись = одна итерация

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a

        # записываем всё, что нужно для аудита
        journal.append({
            "iter": k,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "length": length,
        })

        # условия остановки
        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"

        # обновляем интервал
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    return c, journal, "max_iter"

def print_journal(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
        print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | {'f(c)':>14} | {'b-a':>10}")
        print("-" * 80)
        for row in journal:
            print(f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | {row['c']:>12.6f} | {row['f(c)']:>14.3e} | {row['length']:>10.2e}")


# Задание 1
def task1():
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


# Задание 2
def task2():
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

# Задание 3
def task3():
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

def main():
    task1()
    task2()
    task3()

main()