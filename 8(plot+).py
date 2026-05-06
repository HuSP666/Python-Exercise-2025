import numpy as np
import matplotlib.pyplot as plt
 
x = np.arange(-100, 100, 0.001)
y = x ** 3 / (3 * x + 1)
 
plt.figure()
plt.plot(x, y, linestyle='--', color='red')
plt.xlim((-0.6, 0.6))
plt.ylim((-0.6, 0.6))
plt.xlabel('x')
plt.ylabel('y')
ax = plt.gca()
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
plt.show()
