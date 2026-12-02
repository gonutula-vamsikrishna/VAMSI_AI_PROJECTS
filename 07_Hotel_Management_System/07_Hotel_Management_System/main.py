rooms = {101: None, 102: None, 103: None, 104: None}

def show_rooms():
    for number, guest in rooms.items():
        print(number, "Available" if guest is None else f"Booked by {guest}")

def book():
    try: number = int(input("Room number: "))
    except ValueError: print("Enter a valid room number."); return
    if number not in rooms: print("Room does not exist.")
    elif rooms[number] is not None: print("Room already booked.")
    else:
        name = input("Guest name: ").strip()
        if name: rooms[number] = name; print("Booking confirmed.")

def checkout():
    try: number = int(input("Room number: "))
    except ValueError: print("Enter a valid room number."); return
    if number in rooms and rooms[number] is not None:
        print("Checkout completed for", rooms[number]); rooms[number] = None
    else: print("No active booking for that room.")

if __name__ == "__main__":
    while True:
        print("\n1.Show rooms  2.Book  3.Checkout  4.Exit")
        choice = input("Choose: ").strip()
        if choice == "1": show_rooms()
        elif choice == "2": book()
        elif choice == "3": checkout()
        elif choice == "4": break
        else: print("Invalid option.")
