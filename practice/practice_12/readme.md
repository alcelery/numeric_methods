# Практическая работа: Задачи на отработку (2 задачи)

**Студент:** Кошина Александра Олеговна
**Дата:** 16.12.2026

---

### Задача 1. Линейная аппроксимация с выбросом

**Условие.** Даны 30 измерений: $x_i \sim U(0, 10)$, $y_i = 3x_i + 2 + \varepsilon_i$, где $\varepsilon_i \sim \mathcal{N}(0, 1.5)$. В одну из точек ($i = 15$) подброшен выброс: $y_{15} = y_{15} + 20$.

1. Сгенерируйте данные с `rng = np.random.default_rng(0)`.
2. Постройте МНК-прямую по **всем 30 точкам**.
3. Повторите МНК **без выброса** (30-я точка исключена).
4. Сравните коэффициенты $a, b$ в обоих случаях. Заполните таблицу:

| Случай | $a$ | $b$ | $R^2$ | RMSE |
| :--- | :--- | :--- | :--- | :--- |
| С выбросом | ... | ... | ... | ... |
| Без выброса | ... | ... | ... | ... |
| Истина | 3.0 | 2.0 | — | 1.5 |

5. Постройте два графика остатков — для обоих случаев. Обратите внимание: где остаток в точке выброса?
6. **Вывод (3–4 предложения):** насколько сильно одна точка влияет на МНК? Совпадает ли это с ожиданием «МНК чувствителен к выбросам из-за квадратов»? Как можно было бы уменьшить влияние выброса?


### Скрипт:

``` python
import numpy as np
import matplotlib.pyplot as plt

def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

def metrics(y_true, y_pred):
    residuals = y_true - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y_true))
    return r2, rmse, residuals


# Задача 1. Линейная аппроксимация с выбросом
print("Задача 1")

rng = np.random.default_rng(0)
n = 30
x = rng.uniform(0, 10, n)
eps = rng.normal(0, 1.5, n)
y = 3 * x + 2 + eps
y[15] = y[15] + 20  # выброс в точке i=15

a_all, b_all = least_squares_linear(x, y)
r2_all, rmse_all, res_all, pred_all = metrics(x, y, a_all, b_all)

mask = np.ones(n, dtype=bool)
mask[15] = False
x_clean = x[mask]
y_clean = y[mask]
a_clean, b_clean = least_squares_linear(x_clean, y_clean)
r2_clean, rmse_clean, res_clean, pred_clean = metrics(x_clean, y_clean, a_clean, b_clean)

print("\nСравнение коэффициентов:")
print(f"{'Случай':>12} | {'a':>8} | {'b':>8} | {'R²':>8} | {'RMSE':>8}")
print("-" * 55)
print(f"{'С выбросом':>12} | {a_all:>8.4f} | {b_all:>8.4f} | {r2_all:>8.4f} | {rmse_all:>8.4f}")
print(f"{'Без выброса':>12} | {a_clean:>8.4f} | {b_clean:>8.4f} | {r2_clean:>8.4f} | {rmse_clean:>8.4f}")
print(f"{'Истина':>12} | {'3.0000':>8} | {'2.0000':>8} | {'—':>8} | {'1.5000':>8}")


fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Левый график: остатки с выбросом
axes[0].scatter(pred_all, res_all, alpha=0.7, color='crimson', label='остатки')
axes[0].scatter(pred_all[15], res_all[15], color='black', s=80, zorder=5, label='выброс (i=15)')
axes[0].axhline(0, color='black', lw=1, linestyle='--')
axes[0].set_xlabel('прогноз ŷ')
axes[0].set_ylabel('остаток y − ŷ')
axes[0].set_title('Остатки: с выбросом')
axes[0].grid(True, alpha=0.3)
axes[0].legend()
# Правый график: остатки без выброса
axes[1].scatter(pred_clean, res_clean, alpha=0.7, color='steelblue', label='остатки')
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].set_xlabel('прогноз ŷ')
axes[1].set_ylabel('остаток y − ŷ')
axes[1].set_title('Остатки: без выброса')
axes[1].grid(True, alpha=0.3)
axes[1].legend()

plt.tight_layout()
plt.show()


print("\nВывод:")
print("Одна точка-выброс сильно смещает МНК-прямую. Там коэффициенты a и b заметно")
print("отклоняются от истинных, а RMSE резко возрастает по сравнению с σ=1.5.")
print("Это оправдывает ожидания. МНК чувствителен к выбросам, так как минимизирует")
print("сумму квадратов, и большой остаток в одной точке дает скачок.")
print("Уменьшить влияние выброса можно робастными методами")
print("или предварительным удалением аномальных наблюдений.")
```

### Таблица:

![Таблица](./img/t1_table.png)

### График:

![График](./img/t1_graph.png)

### Вывод:

![Вывод](./img/t1_conc.png)

---

### Задача 2. Выбор модели: линейная или квадратичная

**Условие.** Даны 40 измерений: $x_i \sim U(-5, 5)$, истинная зависимость $y_i = 0.5x_i^2 + x_i + 3 + \varepsilon_i$, где $\varepsilon_i \sim \mathcal{N}(0, 1)$.

1. Сгенерируйте данные с `rng = np.random.default_rng(1)`.
2. Постройте **линейную модель** $y = ax + b$ методом МНК. Посчитайте $R^2$, RMSE.
3. Постройте **квадратичную модель** $y = ax^2 + bx + c$ методом МНК (`np.polyfit(x, y, deg=2)`). Посчитайте $R^2$, RMSE.
4. Постройте **кубическую модель** (`deg=3`). Посчитайте $R^2$, RMSE. Улучшилась ли она существенно по сравнению с квадратичной?
5. Заполните таблицу:

| Модель | $R^2$ | RMSE | Совпадает с истинными коэффициентами? |
| :--- | :--- | :--- | :--- |
| Линейная | ... | ... | — |
| Квадратичная | ... | ... | 0.5, 1.0, 3.0 |
| Кубическая | ... | ... | — |
| Истина | — | 1.0 | — |

6. Постройте два графика остатков: для линейной и квадратичной модели. На каком графике видна систематика (параболическая дуга)?
7. **Вывод (3–5 предложений):** какая модель адекватна? Как график остатков помогает выбрать модель? Почему переход от линейной к квадратичной улучшает $R^2$ существенно, а от квадратичной к кубической — почти нет?

### Скрипт:

``` python
import numpy as np
import matplotlib.pyplot as plt

def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

def metrics(y_true, y_pred):
    residuals = y_true - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y_true))
    return r2, rmse, residuals

# Задача 2. Выбор модели: линейная или квадратичная
print("Задача 2")

rng = np.random.default_rng(1)
n = 40
x = rng.uniform(-5, 5, n)
eps = rng.normal(0, 1, n)
y = 0.5 * x**2 + x + 3 + eps 

# Линейная модель
coef_lin = np.polyfit(x, y, deg=1)
y_pred_lin = np.polyval(coef_lin, x)
r2_lin, rmse_lin, res_lin = metrics(y, y_pred_lin)

# Квадратичная модель
coef_quad = np.polyfit(x, y, deg=2)
y_pred_quad = np.polyval(coef_quad, x)
r2_quad, rmse_quad, res_quad = metrics(y, y_pred_quad)

# Кубическая модель
coef_cub = np.polyfit(x, y, deg=3)
y_pred_cub = np.polyval(coef_cub, x)
r2_cub, rmse_cub, res_cub = metrics(y, y_pred_cub)

print("\nТаблица метрик:")
print(f"{'Модель':>14} | {'R²':>8} | {'RMSE':>8} | Совпадает с истинными коэффициентами?")
print("-" * 75)
print(f"{'Линейная':>14} | {r2_lin:>8.4f} | {rmse_lin:>8.4f} | —")
print(f"{'Квадратичная':>14} | {r2_quad:>8.4f} | {rmse_quad:>8.4f} | "
      f"a={coef_quad[0]:.3f}, b={coef_quad[1]:.3f}, c={coef_quad[2]:.3f} (истина: 0.5, 1.0, 3.0)")
print(f"{'Кубическая':>14} | {r2_cub:>8.4f} | {rmse_cub:>8.4f} | —")
print(f"{'Истина':>14} | {'—':>8} | {'1.0000':>8} | —")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(y_pred_lin, res_lin, alpha=0.7, color='crimson')
axes[0].axhline(0, color='black', lw=1, linestyle='--')
axes[0].set_xlabel('прогноз ŷ')
axes[0].set_ylabel('остаток y − ŷ')
axes[0].set_title('Остатки: линейная модель')
axes[0].grid(True, alpha=0.3)

axes[1].scatter(y_pred_quad, res_quad, alpha=0.7, color='steelblue')
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].set_xlabel('прогноз ŷ')
axes[1].set_ylabel('остаток y − ŷ')
axes[1].set_title('Остатки: квадратичная модель')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\nВывод:")
print("Квадратичная модель адекватна. Ее коэффициенты близки к (0.5, 1, 3),")
print("R^2 примерно равно 0.98, а RMSE примерно равно 0.70. На графике остатков линейной модели")
print("видна параболическая дуга, а у квадратичной остатки хаотичны. Переход к квадратичной")
print("резко улучшает R^2, а к кубической почти не улучшает, так как истинная")
print("зависимость уже квадратична, а куб лишь ловит шум.")
```

### Таблица:

![Таблица](./img/t2_table.png)

### График:

![График](./img/t2_graph.png)

### Вывод:

![Вывод](./img/t2_conc.png)