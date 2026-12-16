try:
    n = 10
    res = n / 0
    print(res)
 except ZeroDivisionError:
    print("error: cannot divide  by zero")   