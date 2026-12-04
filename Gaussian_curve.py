# Plot, derivative, indefinite integral, definite integral (-inf , inf)
# e ** (-x**2)

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import scipy.integrate as sc

x = sp.Symbol("x")

y = sp.exp(-x ** 2)
y_num = sp.lambdify(x, y, 'numpy')
y_latex = sp.latex(y)

# derivative
der = sp.diff(y, x)
print(fr"Derivative of {y} is {der}")

# indefinite integral
indef_integral = sp.integrate(y, x)
print(fr"Indefinite integral of {y} is {indef_integral}")

# definite integral
a = -sp.oo
b = sp.oo

def_integral_sym = sp.integrate(y, (x, a, b))
def_integral_num, _ = sc.quad(y_num, -np.inf, np.inf)
print(f"Definite integral from -inf to inf: {def_integral_sym} (≈ {def_integral_num:.6f})")

# plot the function

x_min = -3
x_max = 3

t = np.linspace(x_min, x_max, 500)
yt = y_num(t)

plt.figure(figsize=(8, 5))

plt.plot(t, yt, color='blue', linewidth=2, label=rf'$f(x) = {y_latex}$')
plt.fill_between(t, yt, color='blue', alpha=0.12, label=rf'$\int_{{-\infty}}^{{\infty}} f(x)\,dx = {sp.latex(def_integral_sym)}$')

plt.xlabel('x')
plt.ylabel('f(x)')


plt.title(rf'Gaussian curve: $f(x) = {y_latex}$')
plt.xlim(x_min, x_max)
plt.ylim(np.min(yt) - 0.1, np.max(yt) + 0.2)
plt.axhline(np.min(yt), color='red', linewidth=1, linestyle='--', alpha=0.4)
plt.axhline(np.max(yt), color='red', linewidth=1, linestyle='--', alpha=0.4)
plt.axvline(0, color='red', linewidth=1, linestyle='--', alpha=0.4)


plt.legend()
plt.grid(True, alpha=0.4)
plt.tight_layout()
plt.show()