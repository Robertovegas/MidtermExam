import random
random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))
print("Original list:")
print(random_numbers)

# Loop through each number in the list
for i in range(len(random_numbers)):
    # Get the current number
    current_number = random_numbers[i]

    # If the number is greater than 50, replace it with a random number between 20 and 30
    if current_number > 50:
        random_numbers[i] = random.randint(20, 30)

    # If the number is less than 50, replace it with the string "XX"
    elif current_number < 50:
        random_numbers[i] = "XX"

    # If the number equals 50, leave it as is (no changes)

print("Modified list:")
print(random_numbers)