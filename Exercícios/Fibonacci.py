def fibonacci(tempo):
    a, b = 0, 1
    for i in range(tempo):
        print(a)
        a, b = b, a + b

fibonacci(1000)