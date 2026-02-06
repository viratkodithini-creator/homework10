age = int(input("Enter your age: "))

if 10 <= age <= 20:
        print(f"Valid age: {age} is between 10 and 20")
elif age < 10:
        print(f"Age {age} is too young")
else:
        print(f"Age {age} is too old")

