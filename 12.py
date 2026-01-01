current_floor = 1
while True:
    user_input = input(f"Current floor: {current_floor}. Enter destination (0 to exit): ")
    if user_input == "0":
        print("Goodbye!")
        break
    try:
        target_floor = int(user_input)
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if target_floor == current_floor:
        print("You are already on this floor.")
    elif target_floor > current_floor:
        print("Going up")
    else:
        print("Going down")
    current_floor = target_floor