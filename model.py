import matplotlib.pyplot as plt
import numpy as np
import math 

# Target function is y = sin(2*pi*x)
# This is training data for input x values and corresponding output t values.

t = np.array([0,1,0,-1,0,1])
Xt = np.array([0,0.25,0.5,0.75,1,1.25])




# Placeholder values for the sake of making the model first.
# M is the order the polynomial goes up to.
# W is a range of placeholder values for the coefficients.


M = 4
w = np.arange(0,M)

functiony = np.zeros(np.size(t))
term = np.zeros(np.size(w))

# for loop representation of the polynomial function.
for j in range(np.size(Xt)):    
    for i in np.arange(0,M):
        term[i] = w[i] * Xt[j]**i

    functiony[j] = sum(term)


# Error function comparing values of function y to the training data.

error = np.zeros(np.size(t))

for i in range(np.size(t)):
    error[i] = 0.5*((functiony[i] - t[i]) ** 2)


<<<<<<< HEAD
# Printing values to check.
print(functiony)
print(error)


# Generated values from the sin function.
=======
print(functiony)
print(error)

>>>>>>> 847711c68bbcceb0e4e30aa84f031084051f12ba
realFunc = np.zeros(np.size(Xt))

for i in range(np.size(Xt)):
    realFunc[i] = math.sin(2*math.pi*Xt[i])


<<<<<<< HEAD
# Plotted both the sin function and the polynomial function respecively
=======

>>>>>>> 847711c68bbcceb0e4e30aa84f031084051f12ba
plt.figure(1)
plt.plot(Xt, realFunc)


plt.figure(2)
plt.plot(Xt, functiony)
plt.show()

