import numpy as np

print("Билет 11. Аппроксимация и МНК")

x = np.array([0, 1, 2, 3, 4])
y = np.array([1, 3, 4, 6, 7])

A = np.column_stack((np.ones(len(x)), x))

ATA = A.T @ A
ATy = A.T @ y

print("A.T @ A:")
print(ATA)

print("A.T @ y:")
print(ATy)

coeff = np.linalg.lstsq(A, y, rcond=None)[0]
a, b = coeff

print("\na =", a)
print("b =", b)

y_pred = a + b*x
print("Прогноз:", y_pred)

e = y - y_pred
SSE = np.sum(e**2)

print("\nОстатки:", e)
print("SSE:", SSE)

cond = np.linalg.cond(ATA)
print("\ncond(A.T @ A):", cond)

# пример, влияния масштаба на МНК
x_lessm = x - np.mean(x)

A_lessm = np.column_stack((np.ones(len(x)), x_lessm))
cond_lessm = np.linalg.cond(A_lessm.T @ A_lessm)

print("После уменьшения масштаба:", cond_lessm)
