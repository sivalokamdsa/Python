items = [
    ("Product1", 10),
    ("Product2", 8),
    ("Product3", 12)
]


items.sort(key=lambda item: item[1], reverse=True)
print(items)
