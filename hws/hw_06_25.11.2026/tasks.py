import numpy as np
import matplotlib.pyplot as plt
import math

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

def newton(f, df, x0, eps=1e-12, max_iter=100):
    """
    Метод Ньютона (касательных).
    Возвращает: (корень, журнал, статус)
    """
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({
        "iter": k,
        "x": x,
        "f(x)": fx,
        "f'(x)": dfx,
        "x_new": x_new,
        "step": abs(x_new - x),
        })
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"

def secant(f, x0, x1, eps=1e-12, max_iter=100):
    """
    Метод секущих.
    Возвращает: (корень, журнал, статус)
    """
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)

    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
        "iter": k,
        "x_prev": x_prev,
        "x_curr": x_curr,
        "f_curr": f_curr,
        "x_new": x_new,
        "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"

def print_journal_newton(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x':>14} | {'f(x)':>14} | {'f\'(x)':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x']:>14.10f} | {row['f(x)']:>14.3e} | "
        f"{row['f\'(x)']:>14.3e} | {row['step']:>10.2e}")

def print_journal_secant(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} | {'шаг'::>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x_prev']:>14.10f} | {row['x_curr']:>14.6f} |"
        f"{row['f_curr']:>14.3e} | {row['step']:>10.2e}")


# Задание 1
def task1():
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


# Задание 2
def task2():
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


# Задание 3
def task3():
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


def main():
    # task1()
    # task2()
    task3()

main()