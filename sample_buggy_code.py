def calculate_average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


scores = [80, 95, 100]
print("Average score:", calculate_average(scores))
