def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i

    return -1
my_list = [5, 12, 8, 23, 16, 2, 38]
target = 16
result = linear_search(my_list, target)
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")