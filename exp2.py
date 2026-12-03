import numpy as np
import math
import statistics
from scipy import stats

# Input two arrays
a = np.array(list(map(int, input("Enter first array: ").split())))
b = np.array(list(map(int, input("Enter second array: ").split())))

if len(a) != len(b):
    print("Arrays must have equal size")

elif len(a) == 0:
    print("Arrays cannot be empty")

elif np.any(b == 0):
    print("Second array should not contain zero")

else:
    # Arithmetic Array Operations
    print("Addition =", np.add(a, b))
    print("Subtraction =", np.subtract(a, b))
    print("Multiplication =", np.multiply(a, b))
    print("Division =", np.divide(a, b))
    print("Exponentiation =", np.power(a, b))
    print("Modulus =", np.mod(a, b))

    # Math Library
    print("Square Root =", [math.sqrt(x) for x in a])

    # Statistics Library
    print("Mean =", statistics.mean(a))
    print("Median =", statistics.median(a))

    # SciPy Library
    print("Z-score =", stats.zscore(a))