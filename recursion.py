def factorial(n):
    if n <= 1:
        print(f"Base case reached: factorial({n}) returns 1")
        return 1

    print(f"Calling factorial({n-1}) from inside factorial({n})")

    result = n * factorial(n-1)

    print(f"Unraveling: factorial({n}) returns {result}")

    return result


num = 5
print("Factorial is:", factorial(num))