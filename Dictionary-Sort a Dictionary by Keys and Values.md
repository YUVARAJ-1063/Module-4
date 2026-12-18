# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program
```
dictionary = {'b': 'banana', 'a': 'apple', 'd': 'orange', 'c': 'grapes'}

# Sort dictionary by keys
sort_keys = dict(sorted(dictionary.items()))

# Sort dictionary by values
sort_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original Dictionary:", dictionary)
print("Dictionary sorted by keys:", sort_keys)
print("Dictionary sorted by values:", sort_values)
```
## Sample Output
![alt text](<Screenshot 2026-12-19 003036.png>)
## Result
Thus, the Python program to sort a dictionary by keys and values in alphabetical order was successfully executed.
