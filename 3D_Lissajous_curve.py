# Plot the 3D Lissajous curve
# x(t) = A sin(at +dx) // y(t) = B sin(bt + dy) // z(t) = C sin(ct + dz)

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# parameters
A, a, dx = 1, 2, 3
B, b, dy = 2, 1, 1
C, c, dz = 3, 3, 2
# note: gcd(a,b,c) = 1 -> closed curve

# symbolic equation
t_sym = sp.Symbol('t')

x_sym = A * sp.sin(a * t_sym + dx)
y_sym = B * sp.sin(b * t_sym + dy)
z_sym = C * sp.sin(c * t_sym + dz)

# Numerical functions
x_num = sp.lambdify(t_sym, x_sym, 'numpy')
y_num = sp.lambdify(t_sym, y_sym, 'numpy')
z_num = sp.lambdify(t_sym, z_sym, 'numpy')

# domain
t = np.linspace(0, 2 * np.pi, 1000)
xt = x_num(t)
yt = y_num(t)
zt = z_num(t)

# 3D plot
fig = plt.figure(figsize=(9, 7.5))
ax = fig.add_subplot(111, projection='3d')

# Projections
dif = 0.5
x_min = np.min(xt) - dif
x_max = np.max(xt) + dif
y_min = np.min(yt) - dif
y_max = np.max(yt) + dif
z_min = np.min(zt) - dif
z_max = np.max(zt) + dif

ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
ax.set_zlim(z_min, z_max)

# plot 3D curve
ax.plot(xt, yt, zt, color='crimson', linewidth=2.4, label=r'$\mathbf{r}(t) = (x(t), y(t), z(t))$')

# plot the projections
# np.full_like() - projection of the curve
ax.plot(xt, yt, np.full_like(zt, z_min), color='royalblue', linestyle='--', linewidth=1.2, alpha=0.75, label=r'$xy$ projection')
ax.plot(np.full_like(xt, x_min), yt, zt, color='seagreen', linestyle='--', linewidth=1.2, alpha=0.75, label=r'$yz$ projection')
ax.plot(xt, np.full_like(yt, y_max), zt, color='darkorange', linestyle='--', linewidth=1.2, alpha=0.75, label=r'$xz$ projection')

# plot the point for t = 0
ax.scatter(xt[0], yt[0], zt[0], color='black', s=40, zorder=5, label=r'$t = 0$ ($2\pi$)')

# Clean axis labels
ax.set_xlabel(r'$x$', labelpad=8)
ax.set_ylabel(r'$y$', labelpad=8)
ax.set_zlabel(r'$z$', labelpad=8)
ax.set_title(rf'3D Lissajous Curve ($a={a}, b={b}, c={c}$, $t \in [0, 2\pi]$)')

# Equal aspect ratio
ax.set_box_aspect([x_max - x_min, y_max - y_min, z_max - z_min])
ax.legend(loc='upper left', frameon=True)

plt.tight_layout()
plt.show()