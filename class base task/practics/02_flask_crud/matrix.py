import numpy as np

student = np . array ([2, 70, 55])
X = np.array([   
    [2, 70, 55],
    [5, 90, 75],  
    [3, 80, 65],
    [6, 95, 85],  
    [1, 60, 50] 
])
print(student.shape)   # (3,)
print(X.shape)         # (5, 3)
def f(x):
   return x**2
x = 3.0
h = 0.0001
derivative = (f(x + h) - f(x)) / h
print(derivative) # approximately 6
