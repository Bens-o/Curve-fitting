import matplotlib.pyplot as plt
import numpy as np
import math

# Placeholder values for the sake of making the algorithm first.
m = np.arange(0,4)
w = np.arange(1,10)
x = 5

# Initialising values
functiony = 0
term = np.zeros(np.size(m))

for i in m:

    term[i] = w[i] * x**i
    functiony = term[i] + functiony

print(functiony)

# To check the value each iteration produces.
print(term)