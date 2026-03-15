import matplotlib.pyplot as plt
import numpy as np
import math

# Placeholder values for the sake of making the algorithm first.
M = np.arange(0,4)
w = np.arange(0,np.size(M))
x = np.arange(0,4)


sum1 = w[0]

for i in M:
    sum1 = sum1 + w[i]*(x**i)

print(sum1)




plt.plot(x, sum1)

plt.show()
