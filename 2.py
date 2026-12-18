def merge(dict1, dict2):
    dict3 = {**dict1, **dict2}
    return dict3

dict1 = {'a': 10, 'b': 20}
dict2 = {'c': 30, 'd': 40}

result = merge(dict1, dict2)

print("Merged Dictionary:", result)