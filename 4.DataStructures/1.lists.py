# --------------------------------------------------------------------------------------------#
#                                  Basic Lists                                               #
# -------------------------------------------------------------------------------------------#
# arr = [1, 2, 3, 4, 5]
# letters = ["a", "b", "c"]
# matrix = [[0, 1], [2, 3]]
# zeros = [0] * 10
# combined = zeros + letters
# print(arr)
# print(letters)
# print(matrix)
# print(combined)
# numbers = list(range(10))
# print(numbers)
# chars = list("Hello World")
# print(chars)
# print(len(chars))

arr = [1, 2, "data", 4, 5]
arr = [[0, 1], [2, 3]]
print(arr)
print(type(arr))

zeros = [0] * 10
numbers = list(range(1, 11, 2))
print(zeros + numbers)

name = list("Siva Lokam")
print(type(name))
print(name[0])

name = "temp"
print(len(name))
