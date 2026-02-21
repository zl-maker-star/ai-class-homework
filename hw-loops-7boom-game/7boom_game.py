while True:
    try:
        # 1. User Input: Prompt the user for an integer
        user_input = input("Please enter an integer: ")
        num = int(user_input)

        # 2. Zero Check & Exit Logic
        if num == 0:
            print("0 - out of game, not supported")
            choice = input("do you want to exit? y/n: ").lower()
            if choice == 'y':
                break
            else:
                continue

        # 3. Boom Conditions:
        # Check if divisible by 7 using the modulo operator (%)
        is_divisible = num % 7 == 0
        # Check if '7' is in the string (using abs() to handle negative numbers correctly)
        has_digit_seven = '7' in str(abs(num))

        if is_divisible or has_digit_seven:
            print("Boom!")
        else:
            print("loozer! try again :(")
    except ValueError:
        # Handle non-numeric input errors
        print("Invalid input! Please enter a whole number.")
