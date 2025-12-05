import numpy as np
import matplotlib.pyplot as plt

def V(x, V_0 = 1, a = 1):
    return(-V_0 * (1/(np.cosh(x/a))**2))

a = 1
V_0 = 2

x = np.linspace(-4*a,4*a,100)/a
V = V(x, V_0 = V_0, a = a)/V_0

plt.plot(x,V)
plt.ylabel(fr'V/$V_0$')
plt.xlabel(fr'x/a')
plt.show()

