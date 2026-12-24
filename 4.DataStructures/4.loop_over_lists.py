# letters = ["a", "b", "c"]
# for index, letter in enumerate(letters):
#     print(index, " => ", letter)

# numbers = list(range(1, 101))
# for value in numbers:
#     if (value % 10 == 0):
#         print(value)

data = ["a", "b", "c", "d", "e", "f"]
for index, value in enumerate(data):
    if (value == "d"):
        print(f"{index} => {value}")
        break
