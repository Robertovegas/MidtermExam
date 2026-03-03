# IMMUTABLE --> STRINGS
text = "Hello"
print(text)
# To "change" a string, i must create a new string
text = "J" + text[1:]
print(text)



# MUTABLE --> LISTS
fruits = ["apple", "banana", "cherry"]
print(fruits)      # ['apple', 'banana', 'cherry']
fruits[0] = "orange"
print(fruits)      # ['orange', 'banana', 'cherry']


