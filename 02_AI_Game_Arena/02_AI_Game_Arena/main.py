def play():
    low, high = 1, 100
    print("Think of a whole number from 1 to 100.")
    print("Answer y if my guess is correct, h if your number is higher, l if lower.")
    while low <= high:
        guess = (low + high) // 2
        answer = input(f"Is your number {guess}? (y/h/l): ").strip().lower()
        if answer == "y":
            print("Great! I found your number.")
            return
        if answer == "h":
            low = guess + 1
        elif answer == "l":
            high = guess - 1
        else:
            print("Please enter only y, h, or l.")
    print("Your answers were inconsistent. Let's try again!")

if __name__ == "__main__":
    play()
