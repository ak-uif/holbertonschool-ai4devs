def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)

    if count == 0:
        return None

    average = total / count
    return average


numbers = []

print("Calculating average")
result = calculate_average(numbers)
print("Average:", result)
