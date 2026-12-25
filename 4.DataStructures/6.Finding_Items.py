# letters = ["a", "b", "c", [1, 2, 3]]
# if "d" in letters:
#     print(letters.index("d"))

# print(letters.count("d"))
# print(letters.count([1, 2, 3]))

letters = ["a", "b", "c", "d"]

if "d" in letters:
    print(letters.index("d"))
else:
    print("Not found in list")

print(letters.count("d"))
