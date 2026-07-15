print("_________________________")

while True:

    print()
    print("1 - Even / Odd")
    print("2 - Enter Two Numbers (Calculator)")
    print("3 - Exit")
    print("_________________________")
    print()

    choice = input("Enter Choice: ")

    # 1 - Even / Odd
    if choice == "1":

        number = input("Enter Number: ")

        try:
            number = int(number)

            if number % 2 == 0:
                print("Even زوج")
            else:
                print("Odd فرد")

        except:
            print("Please enter a number not words !")

    # 2 - Calculator
    elif choice == "2":

     while True:

        try:
            num1 = input("Enter num 1 (or type 'menu'): ")
            if num1 == "menu":
                break
            num1 = float(num1)

            num2 = input("Enter num 2 (or type 'menu'): ")
            if num2 == "back":
                break
            num2 = float(num2)

            print("_________________________")
            print()

            print("Operation + =", num1 + num2)
            print("Operation - =", num1 - num2)
            print("Operation * =", num1 * num2)

            if num2 == 0:
                print("Error: Division by zero")
            else:
                print("Operation / =", num1 / num2)

            print()
            print("_________________________")

            # بعد از محاسبه دوباره ادامه می‌دهد

        except:
            print("Invalid input! Try again or type 'menu'")

    # 3 - Exit
    elif choice == "3":

        print("Exiting ...")
        print()
        print("Goodbye user")
        print("_________________________")
        break

    # Invalid choice
    else:
        print("Invalid Choice")