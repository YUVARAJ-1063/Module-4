dictionary = {'b': 'banana', 'a': 'apple', 'd': 'orange', 'c': 'grapes'}

# Sort dictionary by keys
sort_keys = dict(sorted(dictionary.items()))

# Sort dictionary by values
sort_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original Dictionary:", dictionary)
print("Dictionary sorted by keys:", sort_keys)
print("Dictionary sorted by values:", sort_values)