data = [40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
# range(10) -> 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
# data[index]

target = int(input("Target: ")) # "5" -> 5

for index in range(10):
    if data[index] == target:
        print(index)