import random
import numpy as np

# Без numpy

matrix = [[random.randint(1, 100) for _ in range(3)] for _ in range(3)]

print("Масив (вручну):")
for row in matrix:
    print(row)

# сума
total_sum = sum(sum(row) for row in matrix)

# максимум і мінімум
max_value = matrix[0][0]
min_value = matrix[0][0]
max_index = (0, 0)
min_index = (0, 0)

for i in range(3):
    for j in range(3):
        if matrix[i][j] > max_value:
            max_value = matrix[i][j]
            max_index = (i, j)
        if matrix[i][j] < min_value:
            min_value = matrix[i][j]
            min_index = (i, j)

# сортування рядків
sorted_matrix = [sorted(row) for row in matrix]

print("Сума:", total_sum)
print("Максимум:", max_value, "Індекс:", max_index)
print("Мінімум:", min_value, "Індекс:", min_index)

print("Відсортований масив:")
for row in sorted_matrix:
    print(row)


# numpy

np_matrix = np.random.randint(1, 101, (3, 3))

print("\nМасив (numpy):")
print(np_matrix)

np_sum = np.sum(np_matrix)

np_max = np.max(np_matrix)
np_min = np.min(np_matrix)
np_max_index = np.unravel_index(np.argmax(np_matrix), np_matrix.shape)
np_min_index = np.unravel_index(np.argmin(np_matrix), np_matrix.shape)

np_sorted = np.sort(np_matrix, axis=1)

print("Сума:", np_sum)
print("Максимум:", np_max, "Індекс:", np_max_index)
print("Мінімум:", np_min, "Індекс:", np_min_index)

print("Відсортований масив:")
print(np_sorted)