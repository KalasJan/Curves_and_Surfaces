# plot the 3D parametric graph - trefoil knot (trojlistkovy uzel)
# t in [0, 2*pi]
# r(t) = (x, y, z) where
# x = sin(t) + 2sin(2t) // y = cos(t)-2cos(2t) // z = -2sin(3t)

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t_analyst = sp.Symbol('t')

# Symbolic equations
x_exp = sp.sin(t_analyst) + 2 * sp.sin(2 * t_analyst)
y_exp = sp.cos(t_analyst) - 2 * sp.cos(2 * t_analyst)
z_exp = -2 * sp.sin(3 * t_analyst)

# Numerical functions
x_num = sp.lambdify(t_analyst, x_exp, 'numpy')
y_num = sp.lambdify(t_analyst, y_exp, 'numpy')
z_num = sp.lambdify(t_analyst, z_exp, 'numpy')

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
ax.set_title(r'3D Parametric Curve (Trefoil knot) with Coordinate Projections ($t \in [0, 2\pi]$)')

# Equal aspect ratio
ax.set_box_aspect([x_max - x_min, y_max - y_min, z_max - z_min])
ax.legend(loc='upper left', frameon=True)

plt.tight_layout()
plt.show()