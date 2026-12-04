test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

print("The original dictionary:", test_dict)

target_value = int(input("Enter the value you want to check the frequency of: "))

frequency = 0
for key in test_dict:
    if test_dict[key] == target_value:
        frequency += 1

print(f"Frequency of {target_value} is: {frequency}")
