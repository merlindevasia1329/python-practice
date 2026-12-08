def total_marks(*marks):
    count = len(marks)

    if count == 0:
        return 0, 0, 0

    total = sum(marks)
    average = total / count
    return total, count, average

print(total_marks(80, 70, 90))
print(total_marks(65))
print(total_marks())