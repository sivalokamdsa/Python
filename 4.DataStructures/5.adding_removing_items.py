# letters = ["a", "b", "c"]

# letters.append("d")
# letters.insert(2, "test")

# letters.pop(3)
# # letters.pop(99)
# letters.remove("b")
# del letters[0:3]
# print(letters)

# letters.clear()

letters = ["a", "b", "c"]

letters.append("d")  # ["a", "b", "c", "d"]
letters.insert(2, "second")  # ["a", "b","second", "c", "d"]
letters.pop()  # ["a", "b","second", "c"]
letters.pop(1)  # ["a","second", "c"]
del letters[0]  # ["second", "c"]
del letters[1:3]  # ["second"]
print(letters)
