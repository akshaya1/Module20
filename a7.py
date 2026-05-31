import numpy as np

x = 2

relu = max(0, x)

sigmoid = 1 / (1 + np.exp(-x))

tanh = np.tanh(x)

print("ReLU:", relu)
print("Sigmoid:", sigmoid)
print("Tanh:", tanh)