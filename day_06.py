def calculate_average(*marks):
    total = sum(marks)
    average = total / len(marks)

    return average

print(f"Average marks: {calculate_average(85, 90, 78, 92, 88)}")


