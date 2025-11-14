def factorial(x): 
    a = 1 
    for i in range(x):  
        i += 1 
        a *= i 
    return a 
print(factorial(3))