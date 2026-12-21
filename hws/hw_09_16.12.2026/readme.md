# Домашнее задание: Аппроксимация и метод наименьших квадратов

**Студент:** Кошина Александра Олеговна
**Дата:** 22.12.2026

---

## Задача 1. Взвешенный МНК: точки разной точности

**Условие.** Даны 25 измерений `x_i ~ U(0, 10)`, `y_i = 4x_i - 1 + ε_i`. Измерения имеют **разную точность**: первые 10 точек измерены с шумом `σ_1 = 0.5`, остальные 15 — с шумом `σ_2 = 3.0`.

1. Сгенерируйте данные с `rng = np.random.default_rng(3)`. Шум генерируйте отдельно для двух групп с разными `σ`.
2. Постройте **обычный МНК** по всем 25 точкам.
3. Постройте **взвешенный МНК** с весами `w_i = 1/σ_i^2`. Взвешенный МНК минимизирует `S = Σ w_i (y_i - ax_i - b)^2`. Формулы:
   `a = (Σw_i Σw_i x_i y_i - Σw_i x_i Σw_i y_i) / (Σw_i Σw_i x_i^2 - (Σw_i x_i)^2)`,
   `b = (Σw_i y_i - a Σw_i x_i) / Σw_i`.
4. Сравните результаты. Заполните таблицу:

| Метод | a | b | R² | RMSE |
|---|---|---|---|---|
| Обычный МНК | ... | ... | ... | ... |
| Взвешенный МНК | ... | ... | ... | ... |
| Истина | 4.0 | -1.0 | — | — |

5. Постройте график: точки (с разными маркерами для двух групп), обе прямые, истинная прямая.
6. Постройте график остатков для обоих методов. Обратите внимание: где разброс остатков больше?
7. **Вывод (3–5 предложений):** какой метод даёт коэффициенты ближе к истинным? Почему взвешенный МНК «разумнее» обычного, когда точность точек разная? Какое допущение о шуме лежит в основе взвешенного МНК?

### Скрипт:
``` python
# Задача 1. Взвешенный МНК: точки разной точности
rng = np.random.default_rng(3)
n = 25
x = rng.uniform(0, 10, n)

sigma1, sigma2 = 0.5, 3
eps = np.empty(n)
eps[:10] = rng.normal(0, sigma1, 10)   # точные
eps[10:] = rng.normal(0, sigma2, 15)   # шумные

y = 4 * x - 1 + eps  # y = 4x - 1

# Обычный МНК
a_ols, b_ols = least_squares_linear(x, y)
pred_ols = a_ols * x + b_ols
r2_ols, rmse_ols, res_ols = metrics(y, pred_ols)

# Взвешенный МНК
sigma = np.empty(n)
sigma[:10] = sigma1
sigma[10:] = sigma2
w = 1.0 / sigma**2
sqrt_w = np.sqrt(w)

a_wls, b_wls = least_squares_linear(x * sqrt_w, y * sqrt_w)
pred_wls = a_wls * x + b_wls
r2_wls, rmse_wls, res_wls = metrics(y, pred_wls)

print("\nСравнение результатов:")
print(f"{'Метод':>16} | {'a':>8} | {'b':>8} | {'R²':>8} | {'RMSE':>8}")
print("-" * 58)
print(f"{'Обычный МНК':>16} | {a_ols:>8.4f} | {b_ols:>8.4f} | {r2_ols:>8.4f} | {rmse_ols:>8.4f}")
print(f"{'Взвешенный МНК':>16} | {a_wls:>8.4f} | {b_wls:>8.4f} | {r2_wls:>8.4f} | {rmse_wls:>8.4f}")
print(f"{'Истина':>16} | {'4.0000':>8} | {'-1.0000':>8} | {'—':>8} | {'—':>8}")

# График
fig1, ax = plt.subplots(figsize=(10, 6))
ax.scatter(x[:10], y[:10], color='blue', marker='o', s=50, label='σ=0.5')
ax.scatter(x[10:], y[10:], color='red', marker='o', s=50, label='σ=3.0')

x_line = np.linspace(0, 10, 200)
ax.plot(x_line, 4 * x_line - 1, 'g--', lw=1.5, label='истина: 4x − 1')
ax.plot(x_line, a_ols * x_line + b_ols, 'b-', lw=2, label='Обычный МНК')
ax.plot(x_line, a_wls * x_line + b_wls, 'r-', lw=2, label='Взвешенный МН')

ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('Взвешенный МНК: точки разной точности')
ax.grid(True, alpha=0.3); ax.legend()
plt.tight_layout()
plt.show()

# График остатков
fig2, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(pred_ols, res_ols, color='red', alpha=0.7)
axes[0].axhline(0, color='black', lw=1, linestyle='--')
axes[0].set_xlabel('прогноз ŷ'); axes[0].set_ylabel('остаток y − ŷ')
axes[0].set_title('Обычный МНК: остатки')
axes[0].grid(True, alpha=0.3)

axes[1].scatter(pred_wls, res_wls, color='blue', alpha=0.7)
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].set_xlabel('прогноз ŷ'); axes[1].set_ylabel('остаток y − ŷ')
axes[1].set_title('Взвешенный МНК: остатки')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\nВывод:")
print("Взвешенный МНК дает коэффициенты ближе к истинным, чем обычный,")
print("так как точные точки (σ=0.5) получают больший вес, а шумные (σ=3.0) получают меньший.")
print("Обычный МНК размазывает прямую по всем точкам одинаково и сильнее смещается")
print("из-за группы с большим шумом. На графике остатков у него разброс больше.")
print("Взвешенный МНК разумнее, когда точность измерений разная, и исходит из допущения,")
print("что дисперсия шума известна и обратно пропорциональна весу точки.")
```

### Таблица:

![table](./img/t1_tab.png)

### Графики:

![graph](./img/t1_g1.png)

![graph](./img/t1_g2.png)

### Вывод:

![conclusion](./img/t1_conc.png)

---

## Задача 2. Полиномиальная аппроксимация: подбор степени

**Условие.** Даны 50 измерений `x_i ~ U(-3, 3)`, истинная зависимость `y_i = x_i^3 - 2x_i^2 + x_i + 5 + ε_i`, где `ε_i ~ N(0, 2)`.

1. Сгенерируйте данные с `rng = np.random.default_rng(4)`.
2. Постройте полиномы степеней **1, 2, 3, 4, 5** через `np.polyfit`. Для каждой степени посчитайте **R²** и RMSE.
3. Заполните таблицу:

| Степень | R² | RMSE | Совпадает с истиной? |
|---|---|---|---|
| 1 | ... | ... | — |
| 2 | ... | ... | — |
| 3 | ... | ... | x³ - 2x² + x + 5 |
| 4 | ... | ... | — |
| 5 | ... | ... | — |

4. Постройте график: точки и все 5 полиномов на одном графике (разные цвета, легенда).
5. Постройте графики остатков для степеней 1, 3, 5. На каком видна систематика?
6. Обратите внимание на степень 5: RMSE может быть чуть меньше, чем у степени 3, но коэффициенты — «дикие». Объясните, почему **рост степени не всегда улучшает модель**. Это называется **переобучением**.
7. **Вывод (3–5 предложений):** какая степень адекватна и почему? Как по **R²**, RMSE и графику остатков понять, что модель переобучена? Что произойдёт, если предсказывать значение при `x = 4`, используя полином степени 5?

### Скрипт:
``` python
# Задача 2. Полиномиальная аппроксимация: подбор степени
rng = np.random.default_rng(4)
n = 50
x = rng.uniform(-3, 3, n)
eps = rng.normal(0, 2.0, n)
y = x**3 - 2 * x**2 + x + 5 + eps


degrees = [1, 2, 3, 4, 5]
coefs = {}
preds = {}
results = {}

for d in degrees:
    c = np.polyfit(x, y, deg=d)
    y_pred = np.polyval(c, x)
    r2, rmse, res = metrics(y, y_pred)
    coefs[d] = c
    preds[d] = y_pred
    results[d] = (r2, rmse, res)

print("\nТаблица:")
print(f"{'Степень':>8} | {'R²':>8} | {'RMSE':>8} | Совпадает с истиной?")
print("-" * 55)
for d in degrees:
    r2, rmse, _ = results[d]
    match = "x³ − 2x² + x + 5" if d == 3 else "—"
    print(f"{d:>8} | {r2:>8.4f} | {rmse:>8.4f} | {match}")

# Графики
x_line = np.linspace(-3, 3, 300)
y_true_line = x_line**3 - 2 * x_line**2 + x_line + 5

fig1, ax = plt.subplots(figsize=(12, 7))
ax.scatter(x, y, color='black', s=30, alpha=0.7, label='данные')
ax.plot(x_line, y_true_line, 'k--', lw=1.5, label='истина')

colors = ['blue', 'green', 'red', 'purple', 'orange']
for d, col in zip(degrees, colors):
    ax.plot(x_line, np.polyval(coefs[d], x_line), color=col, lw=1.8, label=f'степень {d}')

ax.set_ylim(-20, 50)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('Полиномы степеней 1–5 на одних данных')
ax.grid(True, alpha=0.3); ax.legend()
plt.tight_layout()
plt.show()

# Графики остатков
fig2, axes = plt.subplots(1, 3, figsize=(16, 5))
for ax, d in zip(axes, [1, 3, 5]):
    _, _, res = results[d]
    ax.scatter(preds[d], res, alpha=0.7, color=colors[degrees.index(d)])
    ax.axhline(0, color='black', lw=1, linestyle='--')
    ax.set_xlabel('прогноз ŷ'); ax.set_ylabel('остаток y − ŷ')
    ax.set_title(f'Остатки: степень {d}')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

x_check = 4
y_true_4 = x_check**3 - 2 * x_check**2 + x_check + 5
y_pred_5 = np.polyval(coefs[5], x_check)
print(f"\nПри x = {x_check}: истина = {y_true_4:.2f}, полином степени 5 дает {y_pred_5:.2f}")

print("\nВывод:")
print("Адекватна степень 3, у нее коэффициенты близки к истинным (1, -2, 1, 5),")
print("R^2 высокий, RMSE близок к уровню шума σ=2, остатки хаотичны вокруг нуля.")
print("Степени 1 и 2 имеют систематику в остатках, степень 3 не имеет.")
print("Степень 5 дает чуть меньший RMSE, но коэффициенты дикие. Это переобучение.")
print("При x=4 предсказание степенью 5 даст огромную ошибку из-за старшего члена x^5.")
```

### Таблица:

![table](./img/t2_tab.png)

### Графики:

![graph](./img/t2_g1.png)

![graph](./img/t2_g2.png)

### Вывод:

![conclusion](./img/t2_conc.png)

---

## Задача 3. Многомерная линейная регрессия

**Условие.** Даны 100 измерений `y`, зависящих от двух факторов: `x1, x2 ~ U(0, 5)`, истинная зависимость `y_i = 2x_{1,i} + 3x_{2,i} + 4 + ε_i`, где `ε_i ~ N(0, 1)`.

1. Сгенерируйте данные с `rng = np.random.default_rng(5)`.
2. Постройте **многомерную модель** `y = β_0 + β_1 x_1 + β_2 x_2` методом МНК. Матрица `X` имеет размер `(100, 3)`: первый столбец — единицы, второй — `x_1`, третий — `x_2`. Решение: `β = (X^T X)^{-1} X^T y`.
3. Проверьте результат через `numpy.linalg.lstsq` (или `numpy.linalg.solve` для нормальных уравнений).
4. Заполните таблицу:

| Коэффициент | МНК | NumPy | Истина | Ошибка |
|---|---|---|---|---|
| β₀ | ... | ... | 4.0 | ... |
| β₁ | ... | ... | 2.0 | ... |
| β₂ | ... | ... | 3.0 | ... |

5. Посчитайте **R²** и RMSE.
6. Постройте график: по оси X — прогноз `ŷ`, по оси Y — наблюдение `y`. Идеальное совпадение — прямая `y = ŷ`. Насколько точки близки к этой прямой?
7. Постройте график остатков от `ŷ`.
8. **Вывод (4–5 предложений):** как МНК обобщается с одной переменной на две? Почему формула `β = (X^T X)^{-1} X^T y` работает без изменений? Обратите внимание на первый столбец `X`, состоящий из единиц — что было бы, если бы мы его не добавили?


### Скрипт:
``` python
# Задача 3. Многомерная линейная регрессия
rng = np.random.default_rng(5)
n = 100
x1 = rng.uniform(0, 5, n)
x2 = rng.uniform(0, 5, n)
eps = rng.normal(0, 1.0, n)

y = 4 + 2 * x1 + 3 * x2 + eps

X = np.column_stack([np.ones(n), x1, x2])

beta_ols = np.linalg.solve(X.T @ X, X.T @ y)

beta_lstsq, *_ = np.linalg.lstsq(X, y, rcond=None)

true_beta = np.array([4.0, 2.0, 3.0])
names = ['β0', 'β1', 'β2']

print("\nТаблица коэффициентов:")
print(f"{'Коэффициент':>12} | {'МНК':>10} | {'NumPy':>10} | {'Истина':>8} | {'Ошибка':>10}")
print("-" * 62)
for i, name in enumerate(names):
    err = abs(beta_ols[i] - true_beta[i])
    print(f"{name:>12} | {beta_ols[i]:>10.4f} | {beta_lstsq[i]:>10.4f} | {true_beta[i]:>8.1f} | {err:>10.4f}")

y_pred = X @ beta_ols
r2, rmse, residuals = metrics(y, y_pred)
print(f"\nR^2 = {r2:.4f}")
print(f"RMSE = {rmse:.4f} (истинный шум σ = 1.0)")

# График
fig1, ax1 = plt.subplots(figsize=(8, 8))
ax1.scatter(y_pred, y, color='blue', alpha=0.7, label='наблюдения')
lims = [min(y.min(), y_pred.min()) - 1, max(y.max(), y_pred.max()) + 1]
ax1.plot(lims, lims, 'r--', lw=1.5, label='идеальное совпадение y = ŷ')
ax1.set_xlabel('прогноз ŷ')
ax1.set_ylabel('наблюдение y')
ax1.set_title('Прогноз и наблюдение')
ax1.grid(True, alpha=0.3)
ax1.legend()
plt.tight_layout()
plt.show()

# График остатков
fig2, ax2 = plt.subplots(figsize=(8, 5))
ax2.scatter(y_pred, residuals, color='red', alpha=0.7)
ax2.axhline(0, color='black', lw=1, linestyle='--')
ax2.set_xlabel('прогноз ŷ')
ax2.set_ylabel('остаток y − ŷ')
ax2.set_title('Остатки от прогноза')
ax2.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("\nВывод:")
print("Многомерный МНК обобщает одномерный через матрицу X (100×3),")
print("где столбец единиц соответствует свободному члену β0.")
print("Формула β = (XᵀX)⁻¹Xᵀy остается той же, так как минимизируется та же сумма квадратов,")
print("просто в матричной записи. На практике решают через np.linalg.solve.")
print("Без столбца единиц модель не имела бы свободного члена, и прямая была бы вынуждена")
print("проходить через начало координат, что дало бы смещенные коэффициенты и ошибку.")
```

### Таблица:

![table](./img/t3_tab.png)

### Графики:

![graph](./img/t3_g1.png)

![graph](./img/t3_g2.png)

### Вывод:

![conclusion](./img/t3_conc.png)

