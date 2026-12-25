# numbers = [1, 52, 37, 43, 12, 45]

# print(numbers.sort())  # in place sorting
# print(numbers)

# print(sorted(numbers, reverse=True))  # not in place sorting
# print(numbers)

items = [
    ("Product1", 10),
    ("Product2", 8),
    ("Product3", 12)
]


def sort_item(item):
    return item[1]


items.sort(key=sort_item, reverse=True)
print(items)

print(sorted(items, key=sort_item))
