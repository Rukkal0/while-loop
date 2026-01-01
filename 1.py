while True:
    user_input = input("Enter your age (or type 'stop' to exit): ")
    if user_input.lower() == "stop":
        print("Program stopped.")
        break
    age = int(user_input)
    if age < 18:
        print("You are a minor.")
    elif 18 <= age <= 60:
        print("You are an adult.")
    else:
        print("You are a senior citizen.")
