# # numbers = [1, 52, 37, 43, 12, 45]

# # print(numbers.sort())  # in place sorting
# # print(numbers)

# # print(sorted(numbers, reverse=True))  # not in place sorting
# # print(numbers)

# items = [
#     ("Product1", 10),
#     ("Product2", 8),
#     ("Product3", 12)
# ]


# def sort_item(item):
#     return item[1]


# items.sort(key=sort_item, reverse=True)
# print(items)

# print(sorted(items, key=sort_item))

# ===============================================================
# numbers = [35, 65, 21, 12, 67, 89, 10, 1]

# # numbers.sort(reverse=True)
# # print(numbers)

# data = sorted(numbers, reverse=True)
# print(numbers)
# print(data)

items = [
    ("product1", 10),
    ("product2", 20),
    ("product3", 5),
]


def sort_item(item):
    return item[1]


# items.sort(key=sort_item, reverse=True)
# print(items)

sorted_items = sorted(items, key=sort_item, reverse=True)
print(sorted_items)
