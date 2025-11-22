# Simple Calculator (Simpler with Numbers)

print("Simple Calculator")
print("1. Subtract")
print("2. Divide")
print("3. Multiply")
print("4. Add")

choice = input("Enter choice (1-4): ")

if choice not in ['1', '2', '3', '4']:
    print("Error! You can only enter 1, 2, 3, or 4.")
else:
    a = float(input("First number: "))
    b = float(input("Second number: "))

    if choice == '1':   
        print(a - b)
    elif choice == '2':
        print("Error! Division by zero." if b == 0 else a / b)
    elif choice == '3':
        print(a * b)
    elif choice == '4':
        print(a + b)

