data = {}

while True:
    try:
        entries = int(input("How many student entries do you want to add? "))
        if entries < 0:
            print("Please enter a positive number.")
            continue
        break
    except ValueError:
        print("Invalid input! Please enter a valid whole number.")

for i in range(entries):
    print(f"\n--- Enter details for Student {i+1} ---")
    
    # Keep asking until a unique ID is entered
    while True:
        student_id = input("Enter student ID (ex. id1): ").strip()
        if student_id in data:
            print(f"ID '{student_id}' already exists! Please enter a different ID.")
        else:
            break

    name = input("Enter student name: ").strip()
    student_class = input("Enter class: ").strip()
    subjects = input("Enter subject integration (ex. english, math, science): ").strip()
    
    data[student_id] = {
        'name': [name],
        'class': [student_class],
        'subject_integration': [subjects]
    }

result = {}
for key, value in data.items():
    if value not in result.values():
        result[key] = value

print("\nUnique student entries: ")
print(data)
print(result)
