import math
import numpy as np
import matplotlib.pyplot as plt

nx, ny = .3, .3

x = np.arange(-3.1, -2.9, nx)
y = np.arange(-0.1, 0.1, ny)
X, Y = np.meshgrid(x, y)

# derivative

dy = (-3 * Y) + X + math.e ** (-2 * X)
dx = np.ones(dy.shape)

plt.quiver(X, Y, dx, dy, color='purple')
plt.title('grid plot')
plt.show()
