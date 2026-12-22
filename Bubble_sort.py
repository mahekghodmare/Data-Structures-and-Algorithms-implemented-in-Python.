def bubble_sort(data):
    n = len(data)

    for i in range(n):
        for j in range(0, n-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]

    return data


numbers = [5, 3, 8, 2, 1]

result = bubble_sort(numbers)

print("Sorted list:", result)