while True:
    print("Welcome to the Pattern Generator and Number Analyzer")

    print("Select an option")
    print("1. Right-angled Triangle")
    print("2. Pyramid")
    print("3. Left-angled Triangle")
    print("4. Analyze a range of Numbers")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        rows = int(input("Enter the number of rows: "))

        if rows <= 0:
            print("Invalid rows!")
            continue

        print("Right-angled Triangle:")
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print("*", end=" ")
            print()

    elif choice == 2:
        rows = int(input("Enter the number of rows: "))

        if rows <= 0:
            print("Invalid rows!")
            continue

        print("Pyramid:")
        for i in range(rows):
            for space in range(rows - i - 1):
                print(" ", end=" ")

            for j in range(2 * i + 1):
                print("*", end=" ")

            print()

    elif choice == 3:
        rows = int(input("Enter the number of rows: "))

        if rows <= 0:
            print("Invalid rows!")
            continue

        print("Left-angled Triangle:")
        for i in range(rows, 0, -1):
            for j in range(i):
                print("*", end=" ")
            print()

    elif choice == 4:
        start = int(input("Enter start number: "))
        end = int(input("Enter end number: "))
        total = 0
        print("number analysis")
        for i in range(start, end + 1):
            if 1%2==0:
                print(f"{i} is an even number.")
            else:
                print(f"{i} is an odd number.")
            total=i
        print(f"Sum of all numbers: {total}")
        continue

    elif choice == 5:
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 5.")